import os, json
from pathlib import Path
import cv2
import numpy as np
import pytesseract

# -----------------------------
# Utils
# -----------------------------
def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def imwrite(path: Path, img):
    cv2.imwrite(str(path), img)

def mean_conf_from_data_dict(d):
    # d["conf"] is list of strings; -1 means "not a word"
    confs = []
    n = len(d.get("conf", []))
    for i in range(n):
        try:
            c = float(d["conf"][i])
        except:
            continue
        txt = d.get("text", [""] * n)[i].strip()
        if c >= 0 and txt != "":
            confs.append(c)
    if not confs:
        return 0.0
    return float(np.mean(confs)) / 100.0  # normalize 0..1

def tess_conf_and_text(img, psm=7):
    # IMPORTANT: avoid quotes in config to prevent shlex "No closing quotation"
    whitelist = "0123456789+-=*/()[]{}.,:;=<>xXyYzZ"
    cfg = f"--oem 1 --psm {psm} -l eng " \
          f"-c tessedit_char_whitelist={whitelist} " \
          f"-c preserve_interword_spaces=1"

    # pytesseract expects RGB or gray; keep as gray/binary ok
    try:
        d = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=cfg)
        txt = " ".join([t for t in d.get("text", []) if t.strip() != ""]).strip()
        conf = mean_conf_from_data_dict(d)
        return conf, txt
    except Exception as e:
        # never return None -> prevent unpack error
        return 0.0, f"[TESS_ERR] {repr(e)}"

def symbols_ok(text: str):
    # very simple heuristic: must contain a digit and at least 1 operator or '='
    has_digit = any(ch.isdigit() for ch in text)
    has_op = any(ch in "+-*/=" for ch in text)
    return bool(has_digit and has_op)

# -----------------------------
# Gridkill core (simple but stable)
# -----------------------------
def gridkill_preprocess(bgr):
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)

    # light denoise
    gray_blur = cv2.GaussianBlur(gray, (3,3), 0)

    # adaptive threshold -> binary (white ink-ish)
    bw = cv2.adaptiveThreshold(
        gray_blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 9
    )

    # invert for morphology
    bw_inv = 255 - bw

    h, w = bw_inv.shape[:2]

    # kernels relative to size
    k_h = max(25, w // 30)
    k_v = max(25, h // 30)

    horiz = cv2.morphologyEx(bw_inv, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1)))
    vert  = cv2.morphologyEx(bw_inv, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v)))

    grid_mask = cv2.bitwise_or(horiz, vert)

    # make grid mask a bit thicker for removal
    grid_mask = cv2.dilate(grid_mask, cv2.getStructuringElement(cv2.MORPH_RECT, (3,3)), iterations=1)

    # remove grid by inpainting on gray
    # inpaint expects mask 0/255
    mask_255 = (grid_mask > 0).astype(np.uint8) * 255
    clean = cv2.inpaint(gray, mask_255, 3, cv2.INPAINT_TELEA)

    return gray, bw_inv, grid_mask, clean

def ink_mask_from_clean(clean_gray):
    # threshold to get ink
    # Otsu on blurred clean
    g = cv2.GaussianBlur(clean_gray, (3,3), 0)
    _, bw = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    # small open to remove noise
    bw = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (2,2)), iterations=1)
    return bw  # ink = 255

# -----------------------------
# Segmentation tests
# -----------------------------
def segment_lines_by_projection(ink_bw, min_h=18, gap=8):
    # horizontal projection
    row_sum = (ink_bw > 0).sum(axis=1).astype(np.int32)

    # normalize by width
    w = ink_bw.shape[1]
    density = row_sum / max(1, w)

    # a row is "ink row" if density > threshold
    # threshold depends on noise; keep low but not 0
    thr = max(0.002, float(np.percentile(density, 75)) * 0.35)

    ink_rows = density > thr

    # group consecutive rows into bands
    bands = []
    y0 = None
    for y, flag in enumerate(ink_rows):
        if flag and y0 is None:
            y0 = y
        if (not flag) and y0 is not None:
            y1 = y
            if (y1 - y0) >= min_h:
                bands.append((y0, y1))
            y0 = None
    if y0 is not None:
        y1 = ink_bw.shape[0]
        if (y1 - y0) >= min_h:
            bands.append((y0, y1))

    # merge bands that are close
    merged = []
    for (a,b) in bands:
        if not merged:
            merged.append([a,b])
        else:
            if a - merged[-1][1] <= gap:
                merged[-1][1] = b
            else:
                merged.append([a,b])
    return [(a,b) for a,b in merged]

def bbox_expand(bbox, img_shape, pad=40):
    x0,y0,x1,y1 = bbox
    h,w = img_shape[:2]
    x0 = max(0, x0 - pad); y0 = max(0, y0 - pad)
    x1 = min(w, x1 + pad); y1 = min(h, y1 + pad)
    return (x0,y0,x1,y1)

def crop(img, bbox):
    x0,y0,x1,y1 = bbox
    return img[y0:y1, x0:x1]

def best_ocr_on_roi(roi_gray_or_bin):
    # try multiple PSMs; pick best conf
    psms = [7, 6, 11, 13]
    best = (0.0, "", None)
    for p in psms:
        conf, txt = tess_conf_and_text(roi_gray_or_bin, psm=p)
        if conf > best[0]:
            best = (conf, txt, p)
    return best  # conf, text, psm

# -----------------------------
# Main
# -----------------------------
def run_one(image_path: Path, out_dir: Path):
    bgr = cv2.imread(str(image_path))
    if bgr is None:
        return {"error": f"Cannot read {image_path}"}

    gray, bw_inv, grid_mask, clean = gridkill_preprocess(bgr)
    ink = ink_mask_from_clean(clean)

    ensure_dir(out_dir)
    imwrite(out_dir/"01_gray.png", gray)
    imwrite(out_dir/"02_bin_inv.png", bw_inv)
    imwrite(out_dir/"03_grid_mask.png", grid_mask)
    imwrite(out_dir/"04_clean_gray.png", clean)
    imwrite(out_dir/"05_ink_mask.png", ink)

    # line segmentation on ink mask
    bands = segment_lines_by_projection(ink, min_h=18, gap=8)

    results = {
        "image": str(image_path),
        "bands_total": len(bands),
        "bands": [],
        "conclusion": {}
    }

    # For each band: compute bbox full width
    H,W = ink.shape[:2]
    for i,(y0,y1) in enumerate(bands):
        bbox = (0, y0, W, y1)
        roi_clean = crop(clean, bbox)
        roi_ink = crop(ink, bbox)

        ink_ratio = float((roi_ink>0).mean())

        # OCR on binary from clean (simple)
        # build OCR binary for this ROI
        g = cv2.GaussianBlur(roi_clean, (3,3), 0)
        _, roi_bin = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

        conf, txt, psm = best_ocr_on_roi(roi_bin)

        # expanded ROI test (to check "ROI too small" hypothesis)
        bbox2 = bbox_expand(bbox, clean.shape, pad=80)
        roi2 = crop(clean, bbox2)
        g2 = cv2.GaussianBlur(roi2, (3,3), 0)
        _, roi2_bin = cv2.threshold(g2, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        conf2, txt2, psm2 = best_ocr_on_roi(roi2_bin)

        # save debug crops
        imwrite(out_dir/f"line_{i:02d}_{y0}_{y1}.png", roi_bin)
        imwrite(out_dir/f"line_{i:02d}_{y0}_{y1}_EXP.png", roi2_bin)

        results["bands"].append({
            "i": i,
            "bbox": [int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])],
            "ink_ratio": ink_ratio,
            "ocr_best": {"conf": conf, "psm": psm, "symbols_ok": symbols_ok(txt), "text": txt[:120]},
            "ocr_expanded": {"conf": conf2, "psm": psm2, "symbols_ok": symbols_ok(txt2), "text": txt2[:120]},
        })

    # Summaries to answer 2 questions
    # Q1: is ROI too small? -> if expanded conf >> normal conf
    if results["bands"]:
        normal_best = max(b["ocr_best"]["conf"] for b in results["bands"])
        expanded_best = max(b["ocr_expanded"]["conf"] for b in results["bands"])
    else:
        normal_best = 0.0
        expanded_best = 0.0

    results["conclusion"] = {
        "best_conf_normal": normal_best,
        "best_conf_expanded": expanded_best,
        "roi_too_small_likely": (expanded_best >= normal_best + 0.08),
        "note": "If expanded ROI increases conf a lot => segmentation ROI was too tight/small; otherwise issue is gridkill/OCR itself."
    }
    return results

def main():
    root = Path(r"D:\V10_SYSTEM")
    sample = root/"sample_images"

    # CHANGE THIS to IMG_014 / IMG_015 / IMG_016 as needed
    targets = ["IMG_016.jpg"]

    out_base = root/"02_TASKLOADERS"/"PHASE01_V6_1"/"output"/"debug_segment_sanity_v1"
    ensure_dir(out_base)

    all_res = []
    for t in targets:
        p = sample/t
        dbg = out_base/p.stem
        print(f"\n=== RUN: {p} ===")
        r = run_one(p, dbg)
        all_res.append(r)
        print("bands_total:", r.get("bands_total"))
        print("best_conf_normal:", r.get("conclusion", {}).get("best_conf_normal"))
        print("best_conf_expanded:", r.get("conclusion", {}).get("best_conf_expanded"))
        print("roi_too_small_likely:", r.get("conclusion", {}).get("roi_too_small_likely"))

    out_json = out_base/"results.json"
    out_json.write_text(json.dumps(all_res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n[DONE] Saved:", out_json)

if __name__ == "__main__":
    main()

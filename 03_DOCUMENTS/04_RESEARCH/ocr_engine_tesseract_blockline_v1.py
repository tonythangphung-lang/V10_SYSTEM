import os
from pathlib import Path
import cv2
import numpy as np
import pytesseract


# Nếu máy thầy cần set đường dẫn tesseract.exe thì mở comment và sửa:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


WHITELIST = "0123456789-+()=.,"

def _ensure_dir(p: str | Path):
    Path(p).mkdir(parents=True, exist_ok=True)

def _save(debug_dir, name, img):
    if debug_dir is None:
        return
    _ensure_dir(debug_dir)
    out = str(Path(debug_dir) / name)
    cv2.imwrite(out, img)

def _clahe(gray):
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)

def _grid_remove(gray, debug_dir=None, tag=""):
    """
    Return:
      ink_mask: binary (white ink on black) after removing grid
      ocr_ready: white background + black ink (good for tesseract)
    """
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    g = _clahe(g)

    # adaptive threshold -> ink+grid are white on black
    bin_inv = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY_INV,
        31, 15
    )
    _save(debug_dir, f"{tag}01_bin_inv.png", bin_inv)

    # extract grid lines (tune kernel length depending on resolution)
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (45, 1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 45))

    h = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, h_kernel, iterations=1)
    v = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, v_kernel, iterations=1)
    grid = cv2.bitwise_or(h, v)
    _save(debug_dir, f"{tag}02_grid_mask.png", grid)

    # remove grid from bin
    ink = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid))

    # connect broken strokes a bit
    ink = cv2.morphologyEx(
        ink, cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)),
        iterations=1
    )
    _save(debug_dir, f"{tag}03_ink_mask.png", ink)

    # invert to standard OCR: black ink on white
    ocr_ready = cv2.bitwise_not(ink)
    _save(debug_dir, f"{tag}04_ocr_ready.png", ocr_ready)
    return ink, ocr_ready

def _split_columns(ink_mask, debug_dir=None, tag=""):
    """
    Heuristic: find a vertical low-density valley near center to split into 2 columns.
    Returns list of (x0,x1) column ranges.
    """
    h, w = ink_mask.shape[:2]
    proj = ink_mask.sum(axis=0).astype(np.float32)  # bigger = more ink
    proj = proj / (proj.max() + 1e-6)

    center = w // 2
    search = proj[int(w*0.30):int(w*0.70)]
    valley_x = int(w*0.30) + int(np.argmin(search))

    # verify valley is really "empty"
    if proj[valley_x] < 0.08:
        cols = [(0, max(0, valley_x - 5)), (min(w, valley_x + 5), w)]
    else:
        cols = [(0, w)]

    # debug visualize
    if debug_dir is not None:
        vis = cv2.cvtColor(ink_mask, cv2.COLOR_GRAY2BGR)
        for (x0, x1) in cols:
            cv2.rectangle(vis, (x0, 0), (x1, h-1), (0, 255, 0), 2)
        cv2.line(vis, (valley_x, 0), (valley_x, h-1), (0, 0, 255), 2)
        _save(debug_dir, f"{tag}05_cols.png", vis)

    return cols

def _segment_lines(ink_mask, min_h=22, debug_dir=None, tag=""):
    """
    ink_mask: white ink on black (after grid removed)
    returns list of (y0,y1) line bounds
    """
    h, w = ink_mask.shape[:2]
    row_sum = ink_mask.sum(axis=1).astype(np.float32)
    row_sum = row_sum / (row_sum.max() + 1e-6)

    thr = 0.06  # ink threshold for "this row belongs to text"
    active = row_sum > thr

    lines = []
    y = 0
    while y < h:
        if not active[y]:
            y += 1
            continue
        y0 = y
        while y < h and active[y]:
            y += 1
        y1 = y
        if (y1 - y0) >= min_h:
            lines.append((y0, y1))
    # merge too-close lines
    merged = []
    for (y0, y1) in lines:
        if not merged:
            merged.append([y0, y1])
        else:
            if y0 - merged[-1][1] <= 8:
                merged[-1][1] = y1
            else:
                merged.append([y0, y1])

    lines = [(a, b) for a, b in merged]

    if debug_dir is not None:
        vis = cv2.cvtColor(ink_mask, cv2.COLOR_GRAY2BGR)
        for (y0, y1) in lines:
            cv2.rectangle(vis, (0, y0), (w-1, y1), (255, 0, 0), 2)
        _save(debug_dir, f"{tag}06_lines.png", vis)

    return lines

def _tess_line(ocr_ready_line, psm=7):
    # IMPORTANT: do NOT put quotes in config string (tránh lỗi "No closing quotation")
    cfg = f"--oem 1 --psm {psm} -c tessedit_char_whitelist={WHITELIST}"
    data = pytesseract.image_to_data(
        ocr_ready_line,
        output_type=pytesseract.Output.DICT,
        config=cfg
    )
    texts = []
    confs = []
    for t, c in zip(data["text"], data["conf"]):
        try:
            c = float(c)
        except:
            c = -1.0
        if c > 0 and t.strip():
            texts.append(t.strip())
            confs.append(c)
    text = " ".join(texts).strip()
    conf = float(np.mean(confs)) / 100.0 if confs else 0.0
    return conf, text

def run_ocr(image_path: str, debug_dir: str | None = None):
    img = cv2.imread(image_path)
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "lines": []}

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Step A: remove grid globally (still on full page)
    ink, ocr_ready = _grid_remove(gray, debug_dir=debug_dir, tag="A_")

    # Step B: split columns on ink mask (works better than on raw)
    cols = _split_columns(ink, debug_dir=debug_dir, tag="B_")

    all_lines = []
    for ci, (x0, x1) in enumerate(cols):
        ink_c = ink[:, x0:x1]
        ocr_c = ocr_ready[:, x0:x1]

        _save(debug_dir, f"C_col{ci}_ink.png", ink_c)
        _save(debug_dir, f"C_col{ci}_ocr.png", ocr_c)

        bounds = _segment_lines(ink_c, debug_dir=debug_dir, tag=f"D_col{ci}_")
        for li, (y0, y1) in enumerate(bounds):
            pad = 6
            yy0 = max(0, y0 - pad)
            yy1 = min(ink_c.shape[0], y1 + pad)

            line_img = ocr_c[yy0:yy1, :]

            # OCR with 2 PSMs; choose better
            c7, t7 = _tess_line(line_img, psm=7)
            c13, t13 = _tess_line(line_img, psm=13)
            if c13 > c7:
                conf, text, psm = c13, t13, 13
            else:
                conf, text, psm = c7, t7, 7

            _save(debug_dir, f"E_col{ci}_line{li:02d}_psm{psm}_c{conf:.2f}.png", line_img)

            all_lines.append({
                "col": ci,
                "bbox": [int(x0), int(yy0), int(x1), int(yy1)],
                "conf": float(conf),
                "psm": int(psm),
                "text": text
            })

    # Aggregate
    confs = [x["conf"] for x in all_lines if x["conf"] > 0]
    avg_conf = float(np.mean(confs)) if confs else 0.0
    full_text = "\n".join([x["text"] for x in all_lines if x["text"]]).strip()

    symbols_ok = any(ch in full_text for ch in ["=", "+", "-", "(", ")"])
    return {
        "text": full_text,
        "confidence": avg_conf,
        "symbols_ok": bool(symbols_ok),
        "lines": all_lines
    }

# engine_kmd_v9_hotfix.py
# KMD_v9 HOTFIX: no silent ERROR + ROI + A2/B/C + D(FFT notch) + full debug
from __future__ import annotations

import os
import json
import math
import traceback
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple, Optional

import numpy as np
import cv2

# pytesseract is optional (we degrade gracefully)
try:
    import pytesseract  # type: ignore
    _HAS_TESS = True
except Exception:
    pytesseract = None
    _HAS_TESS = False


# -------------------------
# utils
# -------------------------
def ensure_dir(p: str) -> None:
    os.makedirs(p, exist_ok=True)

def write_json(path: str, obj: Any) -> None:
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def imread_bgr(path: str) -> np.ndarray:
    img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise RuntimeError(f"Cannot read image: {path}")
    return img

def imwrite(path: str, img: np.ndarray) -> None:
    ensure_dir(os.path.dirname(path))
    ext = os.path.splitext(path)[1].lower()
    if ext in [".jpg", ".jpeg"]:
        ok, buf = cv2.imencode(".jpg", img, [int(cv2.IMWRITE_JPEG_QUALITY), 92])
    else:
        ok, buf = cv2.imencode(".png", img)
    if not ok:
        raise RuntimeError(f"Cannot encode image: {path}")
    buf.tofile(path)

def clip01(x: float) -> float:
    return float(max(0.0, min(1.0, x)))

def safe_gray(img_bgr: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

def count_math_tokens(text: str) -> Dict[str, int]:
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-*/()" for ch in text)
    eq = text.count("=")
    return {"digits": int(digits), "ops": int(ops), "eq": int(eq)}

def ocr_tesseract(img_bin: np.ndarray) -> Tuple[str, float]:
    """
    img_bin: uint8 (0/255). We invert to black text on white background for Tesseract.
    Returns (text, conf01).
    """
    if not _HAS_TESS:
        return "", 0.0

    inv = 255 - img_bin
    cfg = "--oem 1 --psm 6 -c tessedit_char_whitelist=0123456789+-=*/()=., "
    data = pytesseract.image_to_data(inv, output_type=pytesseract.Output.DICT, config=cfg, lang="eng")
    confs = []
    words = []
    n = len(data.get("text", []))
    for i in range(n):
        w = (data["text"][i] or "").strip()
        c = float(data["conf"][i]) if str(data["conf"][i]).strip() != "" else -1.0
        if w:
            words.append(w)
        if c >= 0:
            confs.append(c / 100.0)
    text = " ".join(words).strip()
    conf = float(np.mean(confs)) if confs else 0.0
    return text, clip01(conf)


# -------------------------
# metrics: ink / grid / periodicity
# -------------------------
def ink_mask_lab(img_bgr: np.ndarray) -> np.ndarray:
    """
    Robust-ish ink extraction for blue/purple + black: use LAB 'a' and 'b' contrast + adaptive.
    Output: uint8 mask 0/255 where ink likely.
    """
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)

    # normalize channels
    Lf = cv2.GaussianBlur(L, (0, 0), 1.2)
    Af = cv2.GaussianBlur(A, (0, 0), 1.2)
    Bf = cv2.GaussianBlur(B, (0, 0), 1.2)

    # emphasize chroma deviation + darkness
    chroma = cv2.absdiff(Af, np.full_like(Af, 128))
    chromb = cv2.absdiff(Bf, np.full_like(Bf, 128))
    chrom = cv2.addWeighted(chroma, 0.6, chromb, 0.4, 0)

    # combine with dark pixels
    dark = cv2.subtract(np.full_like(Lf, 255), Lf)
    score = cv2.addWeighted(chrom, 0.65, dark, 0.35, 0)

    # adaptive threshold
    thr = cv2.adaptiveThreshold(score, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY, 31, -5)

    # clean small noise
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    thr = cv2.morphologyEx(thr, cv2.MORPH_OPEN, k, iterations=1)
    thr = cv2.morphologyEx(thr, cv2.MORPH_CLOSE, k, iterations=1)
    return thr

def ink_ratio(mask: np.ndarray) -> float:
    return float(np.mean(mask > 0))

def estimate_grid_raw(img_bgr: np.ndarray) -> float:
    """
    grid_raw in ~[0..0.4] typical from edge density of long lines.
    """
    g = safe_gray(img_bgr)
    g = cv2.GaussianBlur(g, (0, 0), 1.0)
    edges = cv2.Canny(g, 60, 160)

    # emphasize long strokes
    h, w = edges.shape[:2]
    min_len = max(40, int(0.10 * min(h, w)))
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=120,
                            minLineLength=min_len, maxLineGap=8)
    if lines is None:
        return 0.0

    # count near-horizontal/vertical lines (grid candidates)
    cnt = 0
    for x1, y1, x2, y2 in lines[:, 0]:
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        if dx < 2 and dy < 2:
            continue
        ang = math.degrees(math.atan2(dy, dx + 1e-6))
        if ang < 10 or ang > 80:  # near H or near V
            cnt += 1

    # soft scale to match thầy: typical ~0.03..0.30
    # Use sqrt to compress big counts.
    raw = math.sqrt(cnt) / 50.0
    return float(min(0.6, raw))

def periodicity_fft(img_gray: np.ndarray, q: float = 99.8) -> Tuple[float, np.ndarray]:
    """
    periodicity score: fraction of spectrum energy in very high peaks.
    q=99.8 percentile for "grid peaks".
    Return (per01, peakmask_uint8)
    """
    f = np.fft.fft2(img_gray.astype(np.float32))
    fshift = np.fft.fftshift(f)
    mag = np.log1p(np.abs(fshift))

    # exclude center low freq region
    h, w = mag.shape
    cy, cx = h // 2, w // 2
    rr = int(0.05 * min(h, w))
    mag2 = mag.copy()
    mag2[cy-rr:cy+rr, cx-rr:cx+rr] = 0.0

    thr = np.percentile(mag2, q)
    peaks = (mag2 >= thr).astype(np.uint8)

    # energy ratio on selected peaks
    e_total = float(np.sum(mag2))
    e_peaks = float(np.sum(mag2 * peaks))
    per = (e_peaks / (e_total + 1e-6)) if e_total > 0 else 0.0
    peakmask = (peaks * 255).astype(np.uint8)
    return clip01(per), peakmask


# -------------------------
# ROI
# -------------------------
def find_rois(mask_ink: np.ndarray, max_rois: int = 3) -> List[Tuple[int, int, int, int]]:
    """
    Find 1..3 large ink blobs => ROIs.
    Returns list of (x,y,w,h) sorted by area desc.
    """
    m = mask_ink.copy()
    h, w = m.shape[:2]

    # connect strokes
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 7))
    m = cv2.dilate(m, k, iterations=1)
    m = cv2.erode(m, k, iterations=1)

    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []
    for c in cnts:
        x, y, bw, bh = cv2.boundingRect(c)
        area = bw * bh
        if area < 0.02 * w * h:
            continue
        # pad
        pad = int(0.02 * min(w, h))
        x0 = max(0, x - pad); y0 = max(0, y - pad)
        x1 = min(w, x + bw + pad); y1 = min(h, y + bh + pad)
        boxes.append((x0, y0, x1 - x0, y1 - y0))

    if not boxes:
        return [(0, 0, w, h)]

    boxes.sort(key=lambda b: b[2] * b[3], reverse=True)
    return boxes[:max_rois]

def draw_roi_overlay(img_bgr: np.ndarray, boxes: List[Tuple[int,int,int,int]]) -> np.ndarray:
    out = img_bgr.copy()
    for i, (x,y,w,h) in enumerate(boxes, start=1):
        cv2.rectangle(out, (x,y), (x+w, y+h), (0,0,255), 2)
        cv2.putText(out, f"ROI{i}", (x+5, y+25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
    return out


# -------------------------
# Grid kill branches
# -------------------------
def _bin_from_inkmask(mask_ink: np.ndarray) -> np.ndarray:
    # Want text=black on white -> bin with ink as black
    inv = 255 - mask_ink
    return inv

def branch_A2_inpaint_grid(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, np.ndarray], Dict[str, Any]]:
    """
    Line-based grid mask + inpaint (level2).
    """
    g = safe_gray(img_bgr)
    g_bl = cv2.GaussianBlur(g, (0,0), 1.0)
    edges = cv2.Canny(g_bl, 50, 150)

    # detect long lines
    h, w = edges.shape
    min_len = max(30, int(0.12 * min(h, w)))
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, minLineLength=min_len, maxLineGap=10)

    gridmask = np.zeros((h, w), np.uint8)
    cnt = 0
    if lines is not None:
        for x1,y1,x2,y2 in lines[:,0]:
            dx = abs(x2-x1); dy = abs(y2-y1)
            if dx < 2 and dy < 2:
                continue
            ang = math.degrees(math.atan2(dy, dx + 1e-6))
            if ang < 12 or ang > 78:
                cv2.line(gridmask, (x1,y1), (x2,y2), 255, 2)
                cnt += 1

    # thicken grid lines
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
    gridmask = cv2.dilate(gridmask, k, iterations=1)

    # inpaint on grayscale then rebuild BGR
    inpainted = cv2.inpaint(g, gridmask, 3, cv2.INPAINT_TELEA)
    out_bgr = cv2.cvtColor(inpainted, cv2.COLOR_GRAY2BGR)

    mk = {
        "gridmask": gridmask
    }
    meta = {"lines_cnt": int(cnt)}
    return out_bgr, mk, meta

def branch_B_lab_ink(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, np.ndarray], Dict[str, Any]]:
    """
    Use LAB-based ink mask directly; grid tends to be lighter => suppressed.
    """
    m = ink_mask_lab(img_bgr)
    binink = _bin_from_inkmask(m)
    mk = {"binink": binink, "inkmask": m}
    meta = {"note": "LAB ink separation"}
    # Return BGR version for consistency
    out_bgr = cv2.cvtColor(255 - binink, cv2.COLOR_GRAY2BGR)  # ink white on black preview
    return out_bgr, mk, meta

def branch_C_fft_light(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, np.ndarray], Dict[str, Any]]:
    """
    Cheap FFT notch: remove top peaks lightly (keeps ink).
    """
    g = safe_gray(img_bgr).astype(np.float32)
    f = np.fft.fft2(g)
    fs = np.fft.fftshift(f)
    mag = np.log1p(np.abs(fs))

    h, w = g.shape
    cy, cx = h//2, w//2
    rr = int(0.05 * min(h,w))
    mag2 = mag.copy()
    mag2[cy-rr:cy+rr, cx-rr:cx+rr] = 0.0

    thr = np.percentile(mag2, 99.7)
    peaks = (mag2 >= thr).astype(np.uint8)

    # build notch mask (Gaussian around peaks)
    notch = np.ones((h,w), np.float32)
    ys, xs = np.where(peaks > 0)
    for y,x in zip(ys, xs):
        for dy in range(-4,5):
            for dx in range(-4,5):
                yy = y+dy; xx = x+dx
                if 0 <= yy < h and 0 <= xx < w:
                    notch[yy,xx] *= 0.10

    fs2 = fs * notch
    out = np.fft.ifft2(np.fft.ifftshift(fs2))
    out = np.real(out)
    out = np.clip(out, 0, 255).astype(np.uint8)
    out_bgr = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

    mk = {"peakmask": (peaks*255).astype(np.uint8)}
    meta = {"thr": float(thr)}
    return out_bgr, mk, meta

def branch_D_dsp_percentile_notch(img_bgr: np.ndarray, q: float = 99.8) -> Tuple[np.ndarray, Dict[str, np.ndarray], Dict[str, Any]]:
    """
    DSP notch by percentile energy peaks (thầy đề xuất):
    P(u,v) = Percentile(Magnitude_Spectrum, q)
    remove all Mag(u,v) > P
    """
    g = safe_gray(img_bgr).astype(np.float32)
    f = np.fft.fft2(g)
    fs = np.fft.fftshift(f)
    mag = np.log1p(np.abs(fs))

    h, w = g.shape
    cy, cx = h//2, w//2
    rr = int(0.06 * min(h,w))
    mag2 = mag.copy()
    mag2[cy-rr:cy+rr, cx-rr:cx+rr] = 0.0  # keep low-freq structure

    P = float(np.percentile(mag2, q))
    kill = (mag2 > P).astype(np.uint8)

    # hard remove peaks
    fs2 = fs.copy()
    fs2[kill > 0] = 0

    out = np.fft.ifft2(np.fft.ifftshift(fs2))
    out = np.real(out)
    out = np.clip(out, 0, 255).astype(np.uint8)
    out_bgr = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

    mk = {"killmask": (kill*255).astype(np.uint8)}
    meta = {"P": P, "q": float(q), "killed": int(np.sum(kill))}
    return out_bgr, mk, meta


# -------------------------
# AUTO branch selector
# -------------------------
def is_ink_blueish(img_bgr: np.ndarray, mask_ink: np.ndarray) -> bool:
    """
    Heuristic: blue/purple ink tends to have higher B channel in LAB or lower red in BGR.
    """
    ys, xs = np.where(mask_ink > 0)
    if len(xs) < 200:
        return False
    samp = img_bgr[ys, xs]
    b_mean = float(np.mean(samp[:,0]))
    g_mean = float(np.mean(samp[:,1]))
    r_mean = float(np.mean(samp[:,2]))
    # blue-ish if B significantly higher than R
    return (b_mean - r_mean) > 10.0

def choose_branch(grid_norm: float, per: float, blueish: bool) -> str:
    # priority: keep ink > kill grid
    if per >= 0.92 and grid_norm >= 0.55:
        return "D"   # DSP notch strong
    if grid_norm >= 0.65:
        return "A2"  # inpaint long lines
    if blueish and grid_norm >= 0.35:
        return "B"   # LAB ink
    if per >= 0.85:
        return "C"   # light fft
    return "B" if blueish else "A2"


# -------------------------
# main pipeline
# -------------------------
@dataclass
class Calibration:
    p25: float
    p90: float

def norm_grid(raw: float, cal: Calibration) -> float:
    den = (cal.p90 - cal.p25) if (cal.p90 - cal.p25) > 1e-6 else 1.0
    return clip01((raw - cal.p25) / den)

def binarize_for_ocr(img_bgr: np.ndarray) -> np.ndarray:
    g = safe_gray(img_bgr)
    g = cv2.GaussianBlur(g, (0,0), 1.0)
    thr = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY, 31, 7)
    # Make text black on white: if background black, invert later in ocr_tesseract anyway
    return thr

def decide(conf: float, digits: int, ops: int, grid_norm: float, per: float) -> str:
    # thầy yêu cầu 2 ngưỡng
    if conf >= 0.22 and digits >= 8 and ops >= 3:
        return "PASS_HARD"
    if conf >= 0.15 and digits >= 6 and ops >= 2:
        return "PASS_SOFT"
    # dense route condition
    if grid_norm >= 0.80 or per >= 0.92:
        return "OLY_DENSE_ROUTE_4V10"
    return "RECAPTURE"

def process_image(
    img_path: str,
    out_debug_dir: str,
    cal: Calibration,
    max_rois: int = 3
) -> Dict[str, Any]:
    """
    Returns dict:
      decision, best_conf, grid_raw, grid_norm, per, branch, ocr_text, digits/ops/eq, ink_ratio, roi_id, error(optional)
    """
    base = os.path.basename(img_path)
    dbg_prefix = os.path.join(out_debug_dir, base)

    try:
        img = imread_bgr(img_path)

        # ink & ROI
        m_ink = ink_mask_lab(img)
        ir = ink_ratio(m_ink)
        rois = find_rois(m_ink, max_rois=max_rois)
        overlay = draw_roi_overlay(img, rois)
        imwrite(dbg_prefix + "__roi_overlay.png", overlay)

        best = None

        for ridx, (x,y,w,h) in enumerate(rois, start=1):
            roi = img[y:y+h, x:x+w].copy()
            roi_gray = safe_gray(roi)

            # metrics
            graw = estimate_grid_raw(roi)
            gnorm = norm_grid(graw, cal)
            per, peakmask = periodicity_fft(roi_gray, q=99.8)

            # choose branch
            m_ink_roi = ink_mask_lab(roi)
            blu = is_ink_blueish(roi, m_ink_roi)
            br = choose_branch(gnorm, per, blu)

            # run branch
            branch_debug: Dict[str, np.ndarray] = {}
            meta: Dict[str, Any] = {}

            if br == "A2":
                cleaned_bgr, mk, meta = branch_A2_inpaint_grid(roi)
                branch_debug.update(mk)
                bin_img = binarize_for_ocr(cleaned_bgr)
                imwrite(dbg_prefix + f"__roi{ridx}__AUTO__A2__binclean.png", bin_img)
                if "gridmask" in mk:
                    imwrite(dbg_prefix + f"__roi{ridx}__AUTO__A2__gridmask.png", mk["gridmask"])
            elif br == "B":
                _, mk, meta = branch_B_lab_ink(roi)
                bin_img = mk["binink"]
                imwrite(dbg_prefix + f"__roi{ridx}__AUTO__B__binink.png", bin_img)
                imwrite(dbg_prefix + f"__roi{ridx}__AUTO__B__inkmask.png", mk["inkmask"])
            elif br == "C":
                cleaned_bgr, mk, meta = branch_C_fft_light(roi)
                branch_debug.update(mk)
                bin_img = binarize_for_ocr(cleaned_bgr)
                imwrite(dbg_prefix + f"__roi{ridx}__AUTO__C__binclean.png", bin_img)
                if "peakmask" in mk:
                    imwrite(dbg_prefix + f"__roi{ridx}__AUTO__C__peakmask.png", mk["peakmask"])
            else:  # D
                cleaned_bgr, mk, meta = branch_D_dsp_percentile_notch(roi, q=99.8)
                branch_debug.update(mk)
                bin_img = binarize_for_ocr(cleaned_bgr)
                imwrite(dbg_prefix + f"__roi{ridx}__AUTO__D__binclean.png", bin_img)
                if "killmask" in mk:
                    imwrite(dbg_prefix + f"__roi{ridx}__AUTO__D__killmask.png", mk["killmask"])

            # also save FFT peaks (for diagnosis)
            imwrite(dbg_prefix + f"__roi{ridx}__fft_peakmask.png", peakmask)

            text, conf = ocr_tesseract(bin_img)
            tok = count_math_tokens(text)
            dec = decide(conf, tok["digits"], tok["ops"], gnorm, per)

            cand = {
                "image": base,
                "roi_id": ridx,
                "branch": br,
                "grid_raw": float(graw),
                "grid_norm": float(gnorm),
                "per": float(per),
                "ink_ratio": float(ir),
                "ocr_conf": float(conf),
                "ocr_text": text[:5000],
                **tok,
                "decision": dec,
                "branch_meta": meta,
            }

            # pick best ROI by decision rank then conf
            rank = {"PASS_HARD": 3, "PASS_SOFT": 2, "RECAPTURE": 1, "OLY_DENSE_ROUTE_4V10": 0}
            if best is None:
                best = cand
            else:
                if rank.get(cand["decision"], 0) > rank.get(best["decision"], 0):
                    best = cand
                elif rank.get(cand["decision"], 0) == rank.get(best["decision"], 0):
                    if cand["ocr_conf"] > best["ocr_conf"]:
                        best = cand

        assert best is not None
        return best

    except Exception as e:
        tb = traceback.format_exc()
        return {
            "image": base,
            "decision": "ERROR",
            "branch": None,
            "grid_raw": 0.0,
            "grid_norm": 0.0,
            "per": 0.0,
            "ink_ratio": 0.0,
            "ocr_conf": 0.0,
            "digits": 0,
            "ops": 0,
            "eq": 0,
            "ocr_text": "",
            "error": str(e),
            "traceback": tb,
        }


def calibrate_grid_raw(image_paths: List[str]) -> Calibration:
    raws = []
    for p in image_paths:
        try:
            img = imread_bgr(p)
            raw = estimate_grid_raw(img)
            raws.append(raw)
        except Exception:
            continue
    if not raws:
        return Calibration(p25=0.05, p90=0.20)
    p25 = float(np.percentile(raws, 25))
    p90 = float(np.percentile(raws, 90))
    return Calibration(p25=p25, p90=p90)

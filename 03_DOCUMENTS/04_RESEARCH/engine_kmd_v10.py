# engine_kmd_v10.py
# KMD_v10 — Grid kill + ROI + Multi-branch (A2/B/C/D) + PASS_HARD/PASS_SOFT
# Dependencies: opencv-python, numpy. pytesseract optional.
# No matplotlib.

from __future__ import annotations
import os
import cv2
import json
import math
import numpy as np
from typing import Any, Dict, List, Tuple, Optional

try:
    import pytesseract
except Exception:
    pytesseract = None


# ----------------------------
# Utils
# ----------------------------
def write_json(path: str, obj: Any) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def _safe_imwrite(path: str, img: np.ndarray) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cv2.imwrite(path, img)


def _to_gray(img_bgr: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)


def _clip01(x: float) -> float:
    return float(max(0.0, min(1.0, x)))


# ----------------------------
# KPI: peaks/lines/grid_raw
# ----------------------------
def _projection_peaks_count(gray: np.ndarray) -> int:
    """
    Cheap "peaks" proxy: count local maxima on horizontal/vertical projections of edges.
    Grid creates many periodic peaks.
    """
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 50, 150)

    proj_x = edges.sum(axis=0).astype(np.float32)  # vertical line activity
    proj_y = edges.sum(axis=1).astype(np.float32)  # horizontal line activity

    def count_peaks(v: np.ndarray) -> int:
        if v.size < 5:
            return 0
        v = (v - v.min()) / (v.max() - v.min() + 1e-6)
        thr = float(np.percentile(v, 85))
        peaks = 0
        for i in range(2, len(v) - 2):
            if v[i] > thr and v[i] > v[i-1] and v[i] > v[i+1]:
                peaks += 1
        return peaks

    return int(count_peaks(proj_x) + count_peaks(proj_y))


def _grid_raw_score(gray: np.ndarray) -> float:
    """
    grid_raw ~ density of "long straight line energy" in the page.
    We use morphological line extraction on edges and normalize.
    Output roughly 0..~0.3 in your dataset (similar to V7).
    """
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 50, 150)

    h, w = edges.shape[:2]
    k_h = max(25, w // 30)   # horizontal kernel length
    k_v = max(25, h // 30)   # vertical kernel length

    # extract long horizontal lines
    hor = cv2.morphologyEx(edges, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1)))
    ver = cv2.morphologyEx(edges, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v)))

    lines = cv2.bitwise_or(hor, ver)
    line_pixels = float(np.count_nonzero(lines))
    area = float(h * w)

    # normalize to be comparable to your 0.03~0.26 scale
    # if full-page grid: line_pixels/area can be ~0.02..0.06 after OPEN; boost slightly
    score = _clip01((line_pixels / area) * 4.0)
    return float(score)


def _ink_ratio(gray: np.ndarray) -> float:
    # ink-ish pixels (dark)
    return float(np.mean(gray < 180))


def _ocr_read(processed_gray: np.ndarray) -> Tuple[str, float, int, int, int]:
    """
    Return: text, conf(0..1), digits_count, ops_count, eq_count
    Uses pytesseract if available.
    """
    if pytesseract is None:
        return "", 0.0, 0, 0, 0

    # Tesseract likes black text on white background
    img = processed_gray
    if img.mean() < 127:
        img = 255 - img

    # mild denoise
    img = cv2.medianBlur(img, 3)

    whitelist = "0123456789+-*/=()[]{}.,"
    config = r"--oem 3 --psm 6 -c tessedit_char_whitelist=" + whitelist

    try:
        data = pytesseract.image_to_data(img, config=config, output_type=pytesseract.Output.DICT)
        confs = []
        words = []
        for c, t in zip(data.get("conf", []), data.get("text", [])):
            try:
                cf = float(c)
            except Exception:
                continue
            if cf > 10 and t and t.strip():
                confs.append(cf)
                words.append(t)
        text = " ".join(words).strip()
        if len(confs) == 0:
            conf = 0.0
        else:
            conf = float(np.mean(confs) / 100.0)
    except Exception:
        return "", 0.0, 0, 0, 0

    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-*/" for ch in text)
    eq = text.count("=")
    return text, float(conf), int(digits), int(ops), int(eq)


def _math_score(ocr_conf: float, digits: int, ops: int, eq: int) -> float:
    # cheap scoring to pick best branch/ROI
    return float(ocr_conf * 2.0 + min(20, digits) * 0.02 + min(10, ops) * 0.04 + min(5, eq) * 0.03)


# ----------------------------
# ROI finder (1..3 boxes)
# ----------------------------
def _find_rois(img_bgr: np.ndarray, max_rois: int = 3) -> List[Tuple[int, int, int, int]]:
    gray = _to_gray(img_bgr)
    # emphasize ink
    thr = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 31, 10)
    thr = cv2.morphologyEx(thr, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7)), iterations=2)

    cnts, _ = cv2.findContours(thr, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    h, w = gray.shape[:2]
    boxes = []
    for c in cnts:
        x, y, ww, hh = cv2.boundingRect(c)
        area = ww * hh
        if area < 0.02 * w * h:
            continue
        if ww < 0.25 * w or hh < 0.18 * h:
            continue
        boxes.append((x, y, ww, hh))

    # fallback: full page
    if not boxes:
        return [(0, 0, w, h)]

    # sort by area desc and keep top
    boxes = sorted(boxes, key=lambda b: b[2] * b[3], reverse=True)[:max_rois]

    # expand margins a bit
    out = []
    for x, y, ww, hh in boxes:
        pad = int(0.02 * max(w, h))
        x2 = max(0, x - pad)
        y2 = max(0, y - pad)
        x3 = min(w, x + ww + pad)
        y3 = min(h, y + hh + pad)
        out.append((x2, y2, x3 - x2, y3 - y2))
    return out


# ----------------------------
# Branch A2 — morphology line removal + inpaint
# ----------------------------
def _grid_kill_A2(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    gray = _to_gray(img_bgr)
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 50, 150)

    h, w = edges.shape[:2]
    k_h = max(35, w // 20)
    k_v = max(35, h // 20)

    hor = cv2.morphologyEx(edges, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1)))
    ver = cv2.morphologyEx(edges, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v)))
    mask = cv2.bitwise_or(hor, ver)

    # thicken mask slightly to cover line thickness
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    # inpaint on BGR to preserve ink
    inp = cv2.inpaint(img_bgr, mask, 3, cv2.INPAINT_TELEA)

    meta = {
        "k_h": int(k_h),
        "k_v": int(k_v),
        "mask_ratio": float(np.count_nonzero(mask) / (h * w + 1e-6))
    }
    return inp, mask, meta


# ----------------------------
# Branch B — LAB/CLAHE + adaptive threshold
# ----------------------------
def _grid_kill_B(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    L2 = clahe.apply(L)

    # adaptive threshold to extract ink
    bin_inv = cv2.adaptiveThreshold(L2, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY_INV, 31, 9)

    # suppress thin grid by opening with small kernels
    bin_clean = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN,
                                 cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)), iterations=1)

    meta = {"note": "LAB+CLAHE+adaptive", "bin_mean": float(bin_clean.mean())}
    # return "processed" as grayscale where text is dark on white
    out = 255 - bin_clean
    mask = bin_clean.copy()
    return cv2.cvtColor(out, cv2.COLOR_GRAY2BGR), mask, meta


# ----------------------------
# Branch D — Grok-style: CLAHE on L + HSV mask grid + inpaint
# ----------------------------
def _grid_kill_D(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    L2 = clahe.apply(L)

    enhanced = cv2.cvtColor(cv2.merge([L2, A, B]), cv2.COLOR_LAB2BGR)

    hsv = cv2.cvtColor(enhanced, cv2.COLOR_BGR2HSV)

    # grid lines are usually low-sat, mid-high value (light blue/gray lines)
    lower = np.array([0, 0, 120], dtype=np.uint8)
    upper = np.array([180, 70, 255], dtype=np.uint8)
    mask = cv2.inRange(hsv, lower, upper)

    # keep thin line-like structures
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)), iterations=1)
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    out = cv2.inpaint(enhanced, mask, 3, cv2.INPAINT_TELEA)
    meta = {"note": "Grok-style CLAHE+HSVmask+inpaint", "mask_ratio": float(np.count_nonzero(mask) / (mask.size + 1e-6))}
    return out, mask, meta


# ----------------------------
# Branch C — FFT notch (DSP idea) with guardrails
# ----------------------------
def _grid_kill_C_fft(img_bgr: np.ndarray, top_percentile: float = 99.8, max_notches: int = 24, notch_r: int = 7) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    gray = _to_gray(img_bgr).astype(np.float32)
    h, w = gray.shape[:2]

    # FFT
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    mag = np.log(np.abs(fshift) + 1.0)

    # threshold on magnitude
    thr = float(np.percentile(mag, top_percentile))

    # avoid center (DC) region
    cy, cx = h // 2, w // 2
    center_r = int(0.06 * min(h, w))  # protect low-freq content (text strokes)
    yy, xx = np.ogrid[:h, :w]
    dist2 = (yy - cy) ** 2 + (xx - cx) ** 2
    center_mask = dist2 <= (center_r * center_r)

    candidates = (mag > thr) & (~center_mask)

    # pick strongest points, limit count
    coords = np.argwhere(candidates)
    if coords.size == 0:
        # no notch found
        meta = {"note": "FFT: no candidates", "thr": thr, "picked": 0}
        return img_bgr.copy(), np.zeros((h, w), np.uint8), meta

    vals = mag[candidates]
    order = np.argsort(vals)[::-1]
    coords = coords[order][:max_notches]

    notch_mask = np.ones((h, w), np.float32)
    # apply symmetric notches (u,v) and (-u,-v) in shifted coords
    picked = 0
    for (y, x) in coords:
        # skip near center again
        if (y - cy) ** 2 + (x - cx) ** 2 < (center_r * center_r):
            continue
        cv2.circle(notch_mask, (int(x), int(y)), notch_r, 0.0, -1)
        # symmetric
        ys = int(2 * cy - y)
        xs = int(2 * cx - x)
        if 0 <= ys < h and 0 <= xs < w:
            cv2.circle(notch_mask, (xs, ys), notch_r, 0.0, -1)
        picked += 1
        if picked >= max_notches:
            break

    # filter
    fshift2 = fshift * notch_mask
    ishift = np.fft.ifftshift(fshift2)
    img_back = np.fft.ifft2(ishift)
    img_back = np.real(img_back)

    # normalize back
    out = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    out_bgr = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

    # visualize notch locations
    viz = (255.0 * (1.0 - notch_mask)).clip(0, 255).astype(np.uint8)

    meta = {"note": "FFT notch", "thr": thr, "picked": int(picked), "center_r": int(center_r), "notch_r": int(notch_r)}
    return out_bgr, viz, meta


# ----------------------------
# Candidate evaluation + decision
# ----------------------------
def _evaluate_candidate(orig_bgr: np.ndarray, proc_bgr: np.ndarray, grid_norm: float) -> Dict[str, Any]:
    proc_gray = _to_gray(proc_bgr)
    text, ocr_conf, digits, ops, eq = _ocr_read(proc_gray)
    peaks = _projection_peaks_count(_to_gray(orig_bgr))
    lines_like = 0  # optional, keep 0 to stay dependency-free

    score = _math_score(ocr_conf, digits, ops, eq)

    pass_hard = (ocr_conf >= 0.20 and digits >= 8 and ops >= 3)
    pass_soft = (ocr_conf >= 0.15 and digits >= 8 and ops >= 3)

    return {
        "ocr_text": text,
        "ocr_conf": float(round(ocr_conf, 3)),
        "digits": int(digits),
        "ops": int(ops),
        "eq": int(eq),
        "peaks_count": int(peaks),
        "lines_detected": int(lines_like),
        "math_score": float(round(score, 4)),
        "pass_hard": bool(pass_hard),
        "pass_soft": bool(pass_soft),
        "grid_norm": float(round(grid_norm, 3)),
    }


def calibrate_grid_norm(grid_raw_list: List[float]) -> Dict[str, float]:
    """
    Similar to V7: use p25 as "almost not dense", p90 as "dense".
    """
    arr = np.array(grid_raw_list, dtype=np.float32)
    p25 = float(np.percentile(arr, 25))
    p90 = float(np.percentile(arr, 90))
    # guardrails
    if p90 - p25 < 1e-3:
        # fallback widen
        p90 = p25 + 0.05
    return {"grid_p25": p25, "grid_p90": p90}


def grid_norm(grid_raw: float, calib: Dict[str, float]) -> float:
    p25 = float(calib["grid_p25"])
    p90 = float(calib["grid_p90"])
    return _clip01((grid_raw - p25) / (p90 - p25 + 1e-6))


def decide(best: Dict[str, Any], dense_thr: float = 0.75) -> str:
    if best["grid_norm"] >= dense_thr:
        return "OLY_DENSE_ROUTE_4V10"
    if best["pass_hard"]:
        return "PASS_HARD"
    if best["pass_soft"]:
        return "PASS_SOFT"
    return "RECAPTURE"


# ----------------------------
# Main API: process_image
# ----------------------------
def process_image(
    img_path: str,
    out_debug_dir: str,
    calib: Dict[str, float],
    max_rois: int = 3,
    dense_thr: float = 0.75,
    save_all_branch_debug: bool = True,
) -> Dict[str, Any]:
    """
    Returns dict with KPIs and decision for this image.
    Writes debug images to out_debug_dir.
    """
    try:
        img = cv2.imread(img_path)
        if img is None:
            raise RuntimeError(f"cv2.imread failed: {img_path}")

        base_name = os.path.basename(img_path)
        os.makedirs(out_debug_dir, exist_ok=True)

        gray = _to_gray(img)
        graw = _grid_raw_score(gray)
        gnorm = grid_norm(graw, calib)
        ink = _ink_ratio(gray)

        rois = _find_rois(img, max_rois=max_rois)
        # ROI overlay debug
        overlay = img.copy()
        for i, (x, y, w, h) in enumerate(rois, start=1):
            cv2.rectangle(overlay, (x, y), (x + w, y + h), (0, 0, 255), 3)
            cv2.putText(overlay, f"ROI{i}", (x + 10, y + 35), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2)
        _safe_imwrite(os.path.join(out_debug_dir, f"{base_name}__roi_overlay.png"), overlay)

        # Evaluate each ROI and each branch
        best_overall = None

        for ri, (x, y, w, h) in enumerate(rois, start=1):
            roi = img[y:y+h, x:x+w].copy()

            candidates: List[Tuple[str, np.ndarray, np.ndarray, Dict[str, Any]]] = []

            # A2
            a2_img, a2_mask, a2_meta = _grid_kill_A2(roi)
            candidates.append(("A2", a2_img, a2_mask, a2_meta))

            # B
            b_img, b_mask, b_meta = _grid_kill_B(roi)
            candidates.append(("B", b_img, b_mask, b_meta))

            # D (Grok-style)
            d_img, d_mask, d_meta = _grid_kill_D(roi)
            candidates.append(("D", d_img, d_mask, d_meta))

            # C FFT (only if grid looks periodic-ish; heuristic: gnorm mid/high)
            if gnorm >= 0.20:
                c_img, c_viz, c_meta = _grid_kill_C_fft(roi, top_percentile=99.8, max_notches=24, notch_r=7)
                candidates.append(("C", c_img, c_viz, c_meta))

            roi_best = None
            for br, proc_bgr, mask_img, meta in candidates:
                eva = _evaluate_candidate(roi, proc_bgr, gnorm)
                eva.update({
                    "branch": br,
                    "roi_index": int(ri),
                    "roi_box": [int(x), int(y), int(w), int(h)],
                    "grid_raw": float(round(graw, 4)),
                    "ink_ratio": float(round(ink, 4)),
                })

                # save debug images
                if save_all_branch_debug:
                    _safe_imwrite(os.path.join(out_debug_dir, f"{base_name}__roi{ri}__{br}__mask.png"), mask_img if mask_img.ndim == 2 else _to_gray(mask_img))
                    _safe_imwrite(os.path.join(out_debug_dir, f"{base_name}__roi{ri}__{br}__proc.png"), proc_bgr)

                if roi_best is None or eva["math_score"] > roi_best["math_score"]:
                    roi_best = eva
                    roi_best["_best_proc_bgr"] = proc_bgr

            # keep ROI best
            if roi_best is not None:
                if best_overall is None or roi_best["math_score"] > best_overall["math_score"]:
                    best_overall = roi_best

        if best_overall is None:
            raise RuntimeError("No ROI candidates produced")

        decision = decide(best_overall, dense_thr=dense_thr)
        best_overall["decision"] = decision

        # Save chosen output
        chosen = best_overall.get("_best_proc_bgr")
        if chosen is not None:
            _safe_imwrite(os.path.join(out_debug_dir, f"{base_name}__BEST__{best_overall['branch']}__roi{best_overall['roi_index']}.png"), chosen)

        # Peaks plot (simple image)
        peaks_img = _make_peaks_plot(gray)
        _safe_imwrite(os.path.join(out_debug_dir, f"{base_name}__peaks_plot.png"), peaks_img)

        # cleanup internal
        if "_best_proc_bgr" in best_overall:
            best_overall.pop("_best_proc_bgr", None)

        return best_overall

    except Exception as e:
        return {
            "decision": "ERROR",
            "error_msg": str(e),
            "ocr_conf": 0.0,
            "grid_raw": 0.0,
            "grid_norm": 0.0,
            "branch": None,
        }


def _make_peaks_plot(gray: np.ndarray) -> np.ndarray:
    """
    Draw cheap projection plots (no matplotlib).
    """
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 50, 150)

    proj_x = edges.sum(axis=0).astype(np.float32)
    proj_y = edges.sum(axis=1).astype(np.float32)

    proj_x = (proj_x - proj_x.min()) / (proj_x.max() - proj_x.min() + 1e-6)
    proj_y = (proj_y - proj_y.min()) / (proj_y.max() - proj_y.min() + 1e-6)

    H = 240
    W = 480
    canvas = np.zeros((H, W, 3), np.uint8)

    # draw X projection
    px = cv2.resize((proj_x * 255).astype(np.uint8)[None, :], (W, H//2), interpolation=cv2.INTER_NEAREST)
    px3 = cv2.cvtColor(px, cv2.COLOR_GRAY2BGR)
    canvas[0:H//2, :, :] = px3

    # draw Y projection
    py = cv2.resize((proj_y * 255).astype(np.uint8)[:, None], (W, H//2), interpolation=cv2.INTER_NEAREST)
    py3 = cv2.cvtColor(py, cv2.COLOR_GRAY2BGR)
    canvas[H//2:H, :, :] = py3

    cv2.putText(canvas, "proj_x (vertical lines)", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
    cv2.putText(canvas, "proj_y (horizontal lines)", (10, H//2 + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
    return canvas

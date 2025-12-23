# engine_kmd_v7.py
# KMD_v7: Calibration 2-pass + GridKill L2 (no matplotlib)
from __future__ import annotations

import os
import json
import math
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple, Optional

import cv2
import numpy as np

try:
    import pytesseract
except Exception:
    pytesseract = None


# -----------------------------
# IO helpers
# -----------------------------
def write_json(path: str, obj: Any) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def _safe_imread(path: str) -> np.ndarray:
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Cannot read image: {path}")
    return img


# -----------------------------
# ROI finding (simple + stable)
# -----------------------------
def find_rois(img_bgr: np.ndarray, max_rois: int = 3) -> List[Tuple[int, int, int, int]]:
    """
    Find 1-3 large ink regions:
    - binarize "ink-ish" pixels
    - dilate -> connected components -> pick largest boxes
    Fallback: full image.
    """
    h, w = img_bgr.shape[:2]
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # ink mask: dark pixels
    thr = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                cv2.THRESH_BINARY_INV, 35, 10)
    # Remove thin grid-ish lines a bit (opening)
    thr = cv2.morphologyEx(thr, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    # Expand blobs so text lines connect
    thr = cv2.dilate(thr, cv2.getStructuringElement(cv2.MORPH_RECT, (15, 7)), iterations=2)

    cnts, _ = cv2.findContours(thr, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []
    for c in cnts:
        x, y, bw, bh = cv2.boundingRect(c)
        area = bw * bh
        if area < 0.03 * w * h:
            continue
        # avoid extremely thin bands
        if bh < 0.10 * h and bw > 0.90 * w:
            continue
        boxes.append((area, x, y, bw, bh))

    boxes.sort(reverse=True, key=lambda t: t[0])
    rois = []
    for _, x, y, bw, bh in boxes[:max_rois]:
        # pad
        pad = int(0.02 * max(bw, bh))
        x0 = max(0, x - pad)
        y0 = max(0, y - pad)
        x1 = min(w, x + bw + pad)
        y1 = min(h, y + bh + pad)
        rois.append((x0, y0, x1 - x0, y1 - y0))

    if not rois:
        rois = [(0, 0, w, h)]
    return rois


def draw_roi_overlay(img_bgr: np.ndarray, rois: List[Tuple[int, int, int, int]]) -> np.ndarray:
    out = img_bgr.copy()
    for i, (x, y, w, h) in enumerate(rois, 1):
        cv2.rectangle(out, (x, y), (x + w, y + h), (0, 0, 255), 2)
        cv2.putText(out, f"ROI{i}", (x + 6, y + 24), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    return out


# -----------------------------
# Grid measurement + mask
# -----------------------------
def _extract_grid_mask(gray: np.ndarray) -> np.ndarray:
    """
    Morphology-based grid line extraction (multi-scale).
    Works better than Hough for dense notebook grids.
    """
    # edges-ish binary
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    bin_inv = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                   cv2.THRESH_BINARY_INV, 31, 8)

    h, w = bin_inv.shape[:2]

    # multi-scale line kernels
    h_k_list = [max(15, w // 40), max(25, w // 25), max(35, w // 18)]
    v_k_list = [max(15, h // 40), max(25, h // 25), max(35, h // 18)]

    grid = np.zeros_like(bin_inv)
    for k in h_k_list:
        hk = cv2.getStructuringElement(cv2.MORPH_RECT, (k, 1))
        grid_h = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, hk, iterations=1)
        grid = cv2.bitwise_or(grid, grid_h)

    for k in v_k_list:
        vk = cv2.getStructuringElement(cv2.MORPH_RECT, (1, k))
        grid_v = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, vk, iterations=1)
        grid = cv2.bitwise_or(grid, grid_v)

    # thicken slightly so inpaint removes fully
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid


def _grid_periodicity_score(grid_mask: np.ndarray) -> float:
    """
    Periodicity via FFT peaks on projections (0..1).
    """
    m = (grid_mask > 0).astype(np.float32)
    if m.size == 0:
        return 0.0

    proj_x = m.sum(axis=0)  # vertical lines contribute peaks in x
    proj_y = m.sum(axis=1)  # horizontal lines contribute peaks in y

    def _score_1d(v: np.ndarray) -> float:
        v = v - v.mean()
        if np.allclose(v, 0):
            return 0.0
        spec = np.abs(np.fft.rfft(v))
        if spec.shape[0] < 8:
            return 0.0
        spec[0] = 0  # remove DC
        peak = float(spec.max())
        energy = float(np.sqrt((spec ** 2).mean()) + 1e-6)
        s = peak / energy
        # squash to 0..1
        return float(1.0 - math.exp(-0.25 * s))

    sx = _score_1d(proj_x)
    sy = _score_1d(proj_y)
    return float(max(sx, sy))


def grid_metrics(img_bgr: np.ndarray, roi_xywh: Tuple[int, int, int, int]) -> Dict[str, float]:
    x, y, w, h = roi_xywh
    roi = img_bgr[y:y + h, x:x + w]
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

    grid = _extract_grid_mask(gray)
    raw = float((grid > 0).mean())
    periodic = _grid_periodicity_score(grid)

    return {
        "grid_ratio_raw": raw,
        "grid_periodicity": float(periodic),
    }


# -----------------------------
# GridKill branches
# -----------------------------
def _grid_kill_A2(roi_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
    grid = _extract_grid_mask(gray)
    # inpaint on color image to preserve strokes
    inpainted = cv2.inpaint(roi_bgr, grid, 3, cv2.INPAINT_TELEA)

    # binarize ink after inpaint
    g2 = cv2.cvtColor(inpainted, cv2.COLOR_BGR2GRAY)
    g2 = cv2.GaussianBlur(g2, (3, 3), 0)
    bin_ink = cv2.adaptiveThreshold(g2, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY_INV, 31, 9)

    return bin_ink, grid, {"branch": "A2"}


def _grid_kill_B_LAB(roi_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    LAB split: try channels to emphasize ink vs grid.
    """
    lab = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)

    # Candidate grayscale maps
    cands = {
        "L": L,
        "A": cv2.normalize(cv2.absdiff(A, 128), None, 0, 255, cv2.NORM_MINMAX),
        "B": cv2.normalize(cv2.absdiff(B, 128), None, 0, 255, cv2.NORM_MINMAX),
    }

    best = None
    best_score = -1.0
    best_grid = None
    best_bin = None

    for name, ch in cands.items():
        g = cv2.GaussianBlur(ch, (3, 3), 0)
        bin_inv = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                        cv2.THRESH_BINARY_INV, 31, 7)
        # estimate grid on this candidate
        grid = _extract_grid_mask(ch)
        # want: more ink but not dominated by grid
        ink_ratio = float((bin_inv > 0).mean())
        grid_ratio = float((grid > 0).mean())
        score = ink_ratio - 0.8 * grid_ratio
        if score > best_score:
            best_score = score
            best = name
            best_grid = grid
            best_bin = bin_inv

    return best_bin, best_grid, {"branch": "B", "lab_pick": best}


def _grid_kill_C_FFT(roi_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Cheap FFT notch: suppress strongest periodic peaks (excluding DC).
    This is risky; use when grid_periodicity is high.
    """
    gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    h, w = gray.shape[:2]

    F = np.fft.fftshift(np.fft.fft2(gray))
    mag = np.log1p(np.abs(F))

    cy, cx = h // 2, w // 2
    mag2 = mag.copy()
    # zero out center
    rr = int(0.05 * min(h, w))
    mag2[cy - rr:cy + rr, cx - rr:cx + rr] = 0

    # pick top peaks
    flat = mag2.ravel()
    idxs = np.argpartition(flat, -24)[-24:]
    pts = [np.unravel_index(i, mag2.shape) for i in idxs]

    mask = np.ones((h, w), np.float32)
    notch_r = max(6, int(0.01 * min(h, w)))
    for (py, px) in pts:
        cv2.circle(mask, (int(px), int(py)), notch_r, 0, -1)

    F2 = F * mask
    out = np.real(np.fft.ifft2(np.fft.ifftshift(F2)))
    out = np.clip(out, 0, 1)
    out_u8 = (out * 255).astype(np.uint8)

    # create "grid mask" proxy from before/after difference
    diff = cv2.absdiff((gray * 255).astype(np.uint8), out_u8)
    _, grid_proxy = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # bin ink
    g = cv2.GaussianBlur(out_u8, (3, 3), 0)
    bin_inv = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY_INV, 31, 9)

    return bin_inv, grid_proxy, {"branch": "C"}


# -----------------------------
# OCR + scoring
# -----------------------------
def _ocr_conf_and_text(bin_inv: np.ndarray) -> Tuple[float, str]:
    if pytesseract is None:
        return 0.0, ""

    # Make OCR input: white bg, black text
    ocr_in = 255 - bin_inv
    cfg = "--oem 1 --psm 6 -c tessedit_char_whitelist=0123456789+-=*/()=. "
    try:
        data = pytesseract.image_to_data(ocr_in, output_type=pytesseract.Output.DICT, config=cfg)
        confs = []
        words = []
        for c, t in zip(data.get("conf", []), data.get("text", [])):
            try:
                ci = float(c)
            except Exception:
                continue
            if ci >= 0:
                confs.append(ci)
            if isinstance(t, str) and t.strip():
                words.append(t.strip())
        conf = float(np.mean(confs) / 100.0) if confs else 0.0
        text = " ".join(words)
        return conf, text
    except Exception:
        return 0.0, ""


def _math_counts(text: str) -> Tuple[int, int, int]:
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-*/" for ch in text)
    eq = text.count("=")
    return digits, ops, eq


def _math_score(conf: float, digits: int, ops: int, eq: int) -> float:
    # tuned to be forgiving
    s = 0.45 * conf + 0.03 * min(digits, 20) + 0.08 * min(ops, 10) + 0.10 * min(eq, 5)
    return float(max(0.0, min(1.0, s)))


def _plot_peaks_image(proj: np.ndarray, out_w: int = 420, out_h: int = 160) -> np.ndarray:
    """
    Draw a simple histogram plot using OpenCV (no matplotlib).
    """
    img = np.zeros((out_h, out_w, 3), np.uint8)
    if proj.size < 2:
        return img
    v = proj.astype(np.float32)
    v = v - v.min()
    vmax = float(v.max() + 1e-6)
    v = v / vmax

    xs = np.linspace(0, out_w - 1, num=v.size).astype(int)
    pts = []
    for i, x in enumerate(xs):
        y = int((1.0 - float(v[i])) * (out_h - 1))
        pts.append((x, y))
    for i in range(1, len(pts)):
        cv2.line(img, pts[i - 1], pts[i], (255, 255, 255), 1)
    return img


def _peaks_count(bin_inv: np.ndarray) -> Tuple[int, np.ndarray]:
    """
    Count peaks on horizontal projection of ink.
    """
    m = (bin_inv > 0).astype(np.float32)
    proj = m.sum(axis=1)
    if proj.size < 5:
        return 0, proj

    # smooth
    k = max(5, int(proj.size / 80))
    k = k + 1 if k % 2 == 0 else k
    proj_s = cv2.GaussianBlur(proj.reshape(-1, 1), (1, k), 0).ravel()

    # local maxima count
    thr = proj_s.mean() + 0.6 * proj_s.std()
    peaks = 0
    for i in range(2, len(proj_s) - 2):
        if proj_s[i] > thr and proj_s[i] > proj_s[i - 1] and proj_s[i] > proj_s[i + 1]:
            peaks += 1
    return int(peaks), proj_s


# -----------------------------
# Main processing (per image)
# -----------------------------
@dataclass
class Calib:
    grid_p25: float
    grid_p90: float


def _norm_grid(raw: float, calib: Optional[Calib]) -> float:
    if calib is None:
        # fallback (loose)
        return float(np.clip((raw - 0.06) / (0.16 - 0.06), 0, 1))
    den = max(1e-6, (calib.grid_p90 - calib.grid_p25))
    return float(np.clip((raw - calib.grid_p25) / den, 0, 1))


def process_image(
    image_path: str,
    out_debug_dir: str,
    calib: Optional[Calib] = None,
    pass_soft: float = 0.15,
    pass_hard: float = 0.22,
    dense_norm: float = 0.78,
) -> Dict[str, Any]:
    img = _safe_imread(image_path)
    name = os.path.basename(image_path)

    rois = find_rois(img, max_rois=3)
    os.makedirs(out_debug_dir, exist_ok=True)

    # save roi overlay once
    overlay = draw_roi_overlay(img, rois)
    roi_overlay_path = os.path.join(out_debug_dir, f"{name}__roi_overlay.png")
    cv2.imwrite(roi_overlay_path, overlay)

    best = None
    best_score = -1.0

    for idx, (x, y, w, h) in enumerate(rois, 1):
        roi = img[y:y + h, x:x + w]
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

        gm = _extract_grid_mask(gray)
        grid_raw = float((gm > 0).mean())
        grid_norm = _norm_grid(grid_raw, calib)
        grid_per = _grid_periodicity_score(gm)

        # AUTO branch choose
        # - if periodic & dense -> try C first
        # - else A2
        # - LAB assist if ink colored / complex
        branches = []
        if grid_norm >= dense_norm and grid_per >= 0.55:
            branches = ["C", "A2", "B"]
        elif grid_norm >= 0.55:
            branches = ["A2", "B", "C"]
        else:
            branches = ["B", "A2", "C"]

        for br in branches:
            if br == "A2":
                bin_inv, grid_mask2, meta = _grid_kill_A2(roi)
            elif br == "B":
                bin_inv, grid_mask2, meta = _grid_kill_B_LAB(roi)
            else:
                bin_inv, grid_mask2, meta = _grid_kill_C_FFT(roi)

            ink_ratio = float((bin_inv > 0).mean())
            peaks, proj = _peaks_count(bin_inv)
            conf, text = _ocr_conf_and_text(bin_inv)
            digits, ops, eq = _math_counts(text)
            mscore = _math_score(conf, digits, ops, eq)

            # decision (per ROI+branch)
            if grid_norm >= dense_norm and grid_per >= 0.55:
                decision = "OLY_DENSE_ROUTE_4V10"
            else:
                if conf >= pass_hard and digits >= 8 and (ops + eq) >= 3:
                    decision = "PASS_HARD"
                elif conf >= pass_soft and digits >= 6 and (ops + eq) >= 2:
                    decision = "PASS_SOFT"
                else:
                    decision = "RECAPTURE"

            # debug saves
            tag = f"{name}__roi{idx}__{meta.get('branch','X')}"
            p_bin = os.path.join(out_debug_dir, f"{tag}__bininv.png")
            p_grid = os.path.join(out_debug_dir, f"{tag}__gridmask2.png")
            cv2.imwrite(p_bin, bin_inv)
            cv2.imwrite(p_grid, grid_mask2)

            # peaks plot
            plot = _plot_peaks_image(proj)
            p_plot = os.path.join(out_debug_dir, f"{tag}__peaks.png")
            cv2.imwrite(p_plot, plot)

            # OCR input preview
            p_ocr = os.path.join(out_debug_dir, f"{tag}__ocrin.png")
            cv2.imwrite(p_ocr, 255 - bin_inv)

            record = {
                "image_name": name,
                "roi_index": idx,
                "roi_xywh": [int(x), int(y), int(w), int(h)],
                "branch": meta.get("branch"),
                "grid_ratio_raw": grid_raw,
                "grid_ratio_norm": grid_norm,
                "grid_periodicity": grid_per,
                "peaks_count": int(peaks),
                "ink_ratio": ink_ratio,
                "ocr_conf": conf,
                "digits": int(digits),
                "ops": int(ops),
                "eq": int(eq),
                "math_score": mscore,
                "decision": decision,
                "text": text[:500],
                "paths": {
                    "roi_overlay": roi_overlay_path,
                    "bin_inv": p_bin,
                    "grid_mask2": p_grid,
                    "peaks_plot": p_plot,
                    "ocr_in": p_ocr,
                },
            }

            # pick best: prioritize PASS then high mscore
            rank = (2 if decision == "PASS_HARD" else 1 if decision == "PASS_SOFT" else 0)
            score = rank + mscore
            if score > best_score:
                best_score = score
                best = record

    return best if best is not None else {
        "image_name": name,
        "decision": "RECAPTURE",
        "ocr_conf": 0.0,
        "grid_ratio_raw": 0.0,
        "grid_ratio_norm": 0.0,
        "grid_periodicity": 0.0,
        "math_score": 0.0,
        "text": "",
        "paths": {"roi_overlay": roi_overlay_path},
    }


def grid_raw_only(image_path: str) -> float:
    img = _safe_imread(image_path)
    rois = find_rois(img, max_rois=1)
    x, y, w, h = rois[0]
    roi = img[y:y + h, x:x + w]
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    gm = _extract_grid_mask(gray)
    return float((gm > 0).mean())

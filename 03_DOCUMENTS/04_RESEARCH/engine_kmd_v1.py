# engine_kmd_v1.py
# KMD: MAD DRILL grid-oly breaker for Phase01
# Requires: opencv-python, numpy
# Optional: pytesseract (OCR), opencv-contrib-python (ximgproc)

from __future__ import annotations
import os
import re
import json
import math
import time
from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional, Tuple

import numpy as np
import cv2


# -----------------------------
# Data structures
# -----------------------------
@dataclass
class KMDResult:
    image_name: str
    branch: str
    grid_ratio: float
    ink_ratio: float
    peaks_count: int
    lines_detected: int
    ocr_conf: Optional[float]
    digits: int
    ops: int
    eq: int
    math_score: float
    decision: str
    notes: str
    paths: Dict[str, str]
    timing_ms: Dict[str, float]


# -----------------------------
# Utilities
# -----------------------------
def _safe_mkdir(p: str) -> None:
    os.makedirs(p, exist_ok=True)

def _to_gray(img_bgr: np.ndarray) -> np.ndarray:
    if len(img_bgr.shape) == 2:
        return img_bgr
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

def _clip01(x: float) -> float:
    return float(max(0.0, min(1.0, x)))

def _regex_counts(text: str) -> Tuple[int, int, int]:
    digits = len(re.findall(r"\d", text))
    ops = len(re.findall(r"[\+\-\*\/\(\)]", text))
    eq = text.count("=")
    return digits, ops, eq

def _math_score(digits: int, ops: int, eq: int) -> float:
    # Cheap heuristic: digits carry most signal; ops matter; '=' bonus
    s = min(1.0, (digits / 12.0) * 0.55 + (ops / 6.0) * 0.35 + (1.0 if eq > 0 else 0.0) * 0.10)
    return float(s)

def _write_image(path: str, img: np.ndarray) -> None:
    # Ensure parent exists
    _safe_mkdir(os.path.dirname(path))
    cv2.imwrite(path, img)

def _norm_u8(img: np.ndarray) -> np.ndarray:
    if img.dtype == np.uint8:
        return img
    x = img.astype(np.float32)
    x = x - x.min()
    if x.max() > 1e-6:
        x = x / x.max()
    return (x * 255).astype(np.uint8)

def _binarize_ink(gray: np.ndarray) -> np.ndarray:
    # Keep ink: adaptive + Otsu fallback
    # Invert assumption: handwriting darker => after threshold, ink=1
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    thr = cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, 7
    )
    # Remove tiny pepper noise
    thr = cv2.medianBlur(thr, 3)
    return thr

def _projection_peaks(bin_img: np.ndarray) -> int:
    # bin_img: ink mask (255 ink, 0 bg) or (0/255)
    x = (bin_img > 0).astype(np.uint8)
    # Sum along axes
    v = x.sum(axis=0).astype(np.float32)
    h = x.sum(axis=1).astype(np.float32)
    # Smooth
    v = cv2.GaussianBlur(v.reshape(1, -1), (1, 21), 0).ravel()
    h = cv2.GaussianBlur(h.reshape(-1, 1), (21, 1), 0).ravel()

    def count_peaks(arr: np.ndarray) -> int:
        if arr.size < 10:
            return 0
        # Normalize
        a = arr - arr.min()
        if a.max() > 1e-6:
            a = a / a.max()
        # Peak threshold
        thr = 0.60
        # Local maxima count
        peaks = 0
        for i in range(1, len(a) - 1):
            if a[i] > thr and a[i] > a[i-1] and a[i] > a[i+1]:
                peaks += 1
        return peaks

    return int(count_peaks(v) + count_peaks(h))

def _hough_lines_count(gray: np.ndarray) -> int:
    # Detect line segments (grid lines give many)
    edges = cv2.Canny(gray, 60, 160)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=120,
                            minLineLength=max(40, gray.shape[1] // 12),
                            maxLineGap=8)
    return int(0 if lines is None else len(lines))

def _grid_ratio_from_lines(gray: np.ndarray) -> float:
    # Use Hough lines density as proxy
    cnt = _hough_lines_count(gray)
    # Scale: 0..1 with soft saturation
    # Tune: 0 lines => 0, 250 lines => ~1
    r = 1.0 - math.exp(-cnt / 120.0)
    return _clip01(r)

def _ink_ratio(bin_ink: np.ndarray) -> float:
    # ratio of ink pixels
    return _clip01(float((bin_ink > 0).mean()))

# -----------------------------
# Branch A: geometry/physical kill
# -----------------------------
def gridkill_branch_A(gray: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Remove grid via line detection + inpaint.
    Output:
      mask_grid (255=grid), img_nogrid (uint8), info
    """
    t0 = time.time()
    mask = np.zeros_like(gray, dtype=np.uint8)

    # Strong edges for lines
    edges = cv2.Canny(gray, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180,
                            threshold=140,
                            minLineLength=max(60, gray.shape[1] // 10),
                            maxLineGap=6)
    kept = 0
    if lines is not None:
        for x1, y1, x2, y2 in lines[:, 0]:
            dx = abs(x2 - x1)
            dy = abs(y2 - y1)
            # Keep near-horizontal or near-vertical (grid)
            if dx < 8 or dy < 8:
                kept += 1
                cv2.line(mask, (x1, y1), (x2, y2), 255, 2)

    # Thicken a bit to cover grid stroke
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    mask = cv2.dilate(mask, k, iterations=1)

    # Inpaint to remove grid and preserve ink
    img_nogrid = cv2.inpaint(gray, mask, 3, cv2.INPAINT_TELEA)
    info = {"hough_lines_total": int(0 if lines is None else len(lines)), "grid_lines_kept": int(kept)}
    info["ms"] = (time.time() - t0) * 1000.0
    return mask, img_nogrid, info

# -----------------------------
# Branch B: ink color separation (HSV/LAB)
# -----------------------------
def gridkill_branch_B(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Try separate ink vs grid using color channels.
    Strategy:
      - LAB: A/B channels often separate blue/purple ink from gray grid
      - Choose best channel by maximizing ink contrast metric
    Returns: mask_grid, img_nogrid_gray, info
    """
    t0 = time.time()
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)

    # Candidate channels: L, A, B (as gray)
    candidates = {"L": L, "A": A, "B": B}

    def contrast_score(ch: np.ndarray) -> float:
        # High std + strong dark tail => likely ink separation
        p10, p50, p90 = np.percentile(ch, [10, 50, 90])
        return float((p90 - p10) + (p50 - p10) * 0.5)

    best_name = max(candidates.keys(), key=lambda k: contrast_score(candidates[k]))
    best = candidates[best_name]

    # Binarize ink on chosen channel
    blur = cv2.GaussianBlur(best, (3, 3), 0)
    # Invert threshold if ink is darker than grid/background
    _, thr = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Estimate grid mask from "thin long lines" on L channel (grid usually lives there)
    grayL = L
    edges = cv2.Canny(grayL, 60, 160)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=130,
                            minLineLength=max(50, grayL.shape[1] // 11),
                            maxLineGap=6)

    mask = np.zeros_like(grayL, dtype=np.uint8)
    kept = 0
    if lines is not None:
        for x1, y1, x2, y2 in lines[:, 0]:
            dx = abs(x2 - x1)
            dy = abs(y2 - y1)
            if dx < 8 or dy < 8:
                kept += 1
                cv2.line(mask, (x1, y1), (x2, y2), 255, 1)
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    # Inpaint grid from L (more stable) to keep characters
    nogrid = cv2.inpaint(grayL, mask, 3, cv2.INPAINT_TELEA)

    info = {
        "best_channel": best_name,
        "hough_lines_total": int(0 if lines is None else len(lines)),
        "grid_lines_kept": int(kept),
        "ms": (time.time() - t0) * 1000.0
    }
    return mask, nogrid, info

# -----------------------------
# Branch C: Frequency kill (FFT notch)
# -----------------------------
def gridkill_branch_C(gray: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    FFT notch suppression for periodic grid.
    Cheap notch: remove strong peaks in magnitude spectrum except center.
    """
    t0 = time.time()
    g = gray.astype(np.float32)
    h, w = g.shape

    # FFT
    f = np.fft.fft2(g)
    fshift = np.fft.fftshift(f)
    mag = np.log1p(np.abs(fshift))

    # Build notch mask
    mask = np.ones((h, w), np.float32)

    # Suppress top-k peaks outside center radius
    cy, cx = h // 2, w // 2
    rr = int(min(h, w) * 0.06)  # protect center low-freq
    mag2 = mag.copy()
    mag2[cy-rr:cy+rr, cx-rr:cx+rr] = 0  # ignore center

    k = 20  # number of notches
    coords = np.dstack(np.unravel_index(np.argsort(mag2.ravel())[::-1][:k], (h, w)))[0]
    notch_r = max(6, int(min(h, w) * 0.010))
    for y, x in coords:
        # circular zero
        cv2.circle(mask, (int(x), int(y)), notch_r, 0.0, -1)
        # symmetric point
        sy, sx = int(2*cy - y), int(2*cx - x)
        if 0 <= sy < h and 0 <= sx < w:
            cv2.circle(mask, (sx, sy), notch_r, 0.0, -1)

    # Apply mask & inverse
    fshift2 = fshift * mask
    ishift = np.fft.ifftshift(fshift2)
    img_back = np.fft.ifft2(ishift)
    img_back = np.real(img_back)

    # Normalize
    nogrid = _norm_u8(img_back)

    # Grid mask (rough): difference highlights removed components
    diff = cv2.absdiff(gray, nogrid)
    _, gridmask = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    info = {
        "notches": int(k),
        "notch_r": int(notch_r),
        "ms": (time.time() - t0) * 1000.0
    }
    return gridmask.astype(np.uint8), nogrid, info

# -----------------------------
# OCR (optional)
# -----------------------------
def try_ocr(gray_or_bin: np.ndarray) -> Tuple[Optional[str], Optional[float], str]:
    """
    Returns: (text, conf01, note)
    If pytesseract is not installed or tesseract missing => (None, None, reason)
    """
    try:
        import pytesseract  # type: ignore
    except Exception as e:
        return None, None, f"NO_PYTESSERACT: {e}"

    # Make sure uint8
    img = gray_or_bin
    if img.dtype != np.uint8:
        img = _norm_u8(img)

    # Prefer single channel
    if len(img.shape) == 3:
        img = _to_gray(img)

    # Config: digits + operators are priority
    config = r"--oem 1 --psm 6 -c tessedit_char_whitelist=0123456789+-*/=()[]xX.,"
    try:
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=config)
        # Collect words and conf
        words = []
        confs = []
        for txt, conf in zip(data.get("text", []), data.get("conf", [])):
            if txt is None:
                continue
            t = txt.strip()
            if not t:
                continue
            try:
                c = float(conf)
            except Exception:
                c = -1.0
            if c >= 0:
                confs.append(c)
            words.append(t)
        text = " ".join(words)
        conf01 = None if len(confs) == 0 else float(np.mean(confs) / 100.0)
        return text, conf01, "OK"
    except Exception as e:
        return None, None, f"OCR_ERROR: {e}"

# -----------------------------
# Decision logic
# -----------------------------
def decide(grid_ratio: float, ink_ratio: float,
           peaks_count: int, lines_detected: int,
           ocr_conf: Optional[float], digits: int, ops: int) -> str:
    # Dense route to 4V10 if clearly grid-dominant but still has ink
    if grid_ratio >= 0.55 and ink_ratio >= 0.01:
        return "OLY_DENSE_ROUTE_4V10"

    # PASS only if OCR exists and meets DoD thresholds
    if ocr_conf is not None:
        if ((peaks_count > 10) or (lines_detected >= 8)) and (ocr_conf >= 0.20) and (digits >= 8) and (ops >= 3):
            return "PASS_PHASE1"

    return "RECAPTURE"

# -----------------------------
# Main API
# -----------------------------
def process_image(img_path: str,
                  out_dir: str,
                  branch: str = "A",
                  save_debug: bool = True) -> KMDResult:
    t_all = time.time()
    name = os.path.basename(img_path)

    img_bgr = cv2.imread(img_path, cv2.IMREAD_COLOR)
    if img_bgr is None:
        raise FileNotFoundError(f"Cannot read image: {img_path}")

    gray = _to_gray(img_bgr)

    t_branch = time.time()
    branch_info: Dict[str, Any] = {}
    if branch.upper() == "A":
        grid_mask, nogrid, branch_info = gridkill_branch_A(gray)
    elif branch.upper() == "B":
        grid_mask, nogrid, branch_info = gridkill_branch_B(img_bgr)
    elif branch.upper() == "C":
        grid_mask, nogrid, branch_info = gridkill_branch_C(gray)
    else:
        raise ValueError("branch must be one of A/B/C")

    ms_branch = (time.time() - t_branch) * 1000.0

    # KPI: grid_ratio from original (not post-kill) to decide dense
    t_kpi = time.time()
    grid_ratio = _grid_ratio_from_lines(gray)

    # Ink ratio after binarize on nogrid (keep ink)
    bin_ink = _binarize_ink(nogrid)
    ink_ratio = _ink_ratio(bin_ink)

    # Peaks/lines measured on bin or gray depending on signal
    peaks_count = _projection_peaks(bin_ink)
    lines_detected = _hough_lines_count(nogrid)

    ms_kpi = (time.time() - t_kpi) * 1000.0

    # OCR attempt (prefer bin_ink for math)
    t_ocr = time.time()
    text, ocr_conf, ocr_note = try_ocr(bin_ink)
    ms_ocr = (time.time() - t_ocr) * 1000.0

    digits, ops, eq = (0, 0, 0)
    if text is not None:
        digits, ops, eq = _regex_counts(text)

    mscore = _math_score(digits, ops, eq)
    decision = decide(grid_ratio, ink_ratio, peaks_count, lines_detected, ocr_conf, digits, ops)

    notes = f"{ocr_note}; branch_info={branch_info}"

    # Save debug images
    debug_dir = os.path.join(out_dir, "debug_images")
    paths: Dict[str, str] = {}
    if save_debug:
        _safe_mkdir(debug_dir)
        p0 = os.path.join(debug_dir, f"{name}__orig.jpg")
        p1 = os.path.join(debug_dir, f"{name}__gridmask.png")
        p2 = os.path.join(debug_dir, f"{name}__nogrid.png")
        p3 = os.path.join(debug_dir, f"{name}__binink.png")
        _write_image(p0, img_bgr)
        _write_image(p1, grid_mask)
        _write_image(p2, nogrid)
        _write_image(p3, bin_ink)
        paths = {"orig": p0, "grid_mask": p1, "nogrid": p2, "bin_ink": p3}

    timing = {
        "branch_ms": float(ms_branch),
        "kpi_ms": float(ms_kpi),
        "ocr_ms": float(ms_ocr),
        "total_ms": float((time.time() - t_all) * 1000.0),
    }

    return KMDResult(
        image_name=name,
        branch=branch.upper(),
        grid_ratio=float(grid_ratio),
        ink_ratio=float(ink_ratio),
        peaks_count=int(peaks_count),
        lines_detected=int(lines_detected),
        ocr_conf=None if ocr_conf is None else float(ocr_conf),
        digits=int(digits),
        ops=int(ops),
        eq=int(eq),
        math_score=float(mscore),
        decision=decision,
        notes=notes,
        paths=paths,
        timing_ms=timing
    )

def save_result_json(res: KMDResult, out_dir: str) -> str:
    _safe_mkdir(out_dir)
    p = os.path.join(out_dir, f"{res.image_name}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(asdict(res), f, ensure_ascii=False, indent=2)
    return p

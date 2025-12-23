"""
engine_kmd_v6.py — KAITO MAD DRILL (KMD) v6
Goal: Grid Kill level-2 (Binary subtraction) to improve PASS_SOFT on grid paper.

Key upgrades vs v5:
- Branch D (MAIN): binary grid subtraction using morphology (horiz/vert) + stroke protection
- grid_ratio: raw (0..~0.3) + normalized mapping (0..1) so thresholds don't collapse
- Debug: saves ROI overlay + per-branch (bin/grid/bin_clean/ocr_input)
- No matplotlib dependency.

Deps:
    pip install opencv-python numpy pytesseract pillow
"""

from __future__ import annotations
import os, json, time, math, re
from typing import Dict, Any, Tuple, Optional, List

import numpy as np
import cv2

try:
    import pytesseract
except Exception:
    pytesseract = None

MATH_WHITELIST = "0123456789+-=()[]{}.,:/xX*^<>"

PASS_HARD_CONF = 0.20
PASS_SOFT_CONF = 0.15

# ---------- IO helpers ----------
def _ensure_dir(p: str) -> None:
    os.makedirs(p, exist_ok=True)

def _read_bgr(path: str) -> np.ndarray:
    img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(path)
    return img

def _save_image(path: str, img: np.ndarray) -> None:
    ext = os.path.splitext(path)[1].lower() or ".png"
    ok, buf = cv2.imencode(ext, img)
    if not ok:
        raise RuntimeError(f"Failed to encode image for {path}")
    buf.tofile(path)

def _to_gray(img_bgr: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

# ---------- core preprocess ----------
def _clahe(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)

def _adaptive_bin_inv(gray: np.ndarray) -> np.ndarray:
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    b = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        35, 10
    )
    return b

def _ink_ratio(bin_inv: np.ndarray) -> float:
    return float(np.count_nonzero(bin_inv) / bin_inv.size)

def _projection_peaks(signal: np.ndarray, thr: float = 0.35) -> int:
    if signal.max() <= 0:
        return 0
    s = signal.astype(np.float32)
    s = s / (s.max() + 1e-6)
    peaks = 0
    for i in range(1, len(s) - 1):
        if s[i] > thr and s[i] > s[i - 1] and s[i] > s[i + 1]:
            peaks += 1
    return int(peaks)

# ---------- grid metrics (raw + norm) ----------
def _grid_metrics(gray: np.ndarray) -> Tuple[Dict[str, Any], np.ndarray]:
    """
    Returns:
      metrics:
        grid_ratio_raw: pixels(grid_lines)/pixels
        grid_ratio_norm: mapped 0..1 by affine clip
        line_energy: same as raw
        periodicity: 0..1 from peak density
        peaks_x, peaks_y
      grid_lines_mask: 0/255 mask (horiz OR vert)
    """
    g = _clahe(gray)
    b = _adaptive_bin_inv(g)  # ink+grid = 255
    h, w = b.shape[:2]

    # Long kernels pick thin straight grid segments
    kx = max(19, w // 55)
    ky = max(19, h // 55)

    horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1))
    vert_kernel  = cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky))

    horiz = cv2.morphologyEx(b, cv2.MORPH_OPEN, horiz_kernel, iterations=1)
    vert  = cv2.morphologyEx(b, cv2.MORPH_OPEN, vert_kernel, iterations=1)

    grid_lines = cv2.bitwise_or(horiz, vert)

    raw = float(np.count_nonzero(grid_lines) / grid_lines.size)  # typical 0.02..0.20
    line_energy = raw

    proj_y = grid_lines.sum(axis=1).astype(np.float32)
    proj_x = grid_lines.sum(axis=0).astype(np.float32)
    peaks_y = _projection_peaks(proj_y, thr=0.25)
    peaks_x = _projection_peaks(proj_x, thr=0.25)
    periodicity = min(1.0, (peaks_x + peaks_y) / 90.0)

    # Normalize raw ratio to 0..1 with robust mapping (tuned for your observed ~0.03–0.12)
    # - below 0.02 => ~0
    # - above 0.14 => ~1
    norm = float(np.clip((raw - 0.02) / 0.12, 0.0, 1.0))

    metrics = {
        "grid_ratio_raw": raw,
        "grid_ratio_norm": norm,
        "line_energy": line_energy,
        "grid_periodicity": periodicity,
        "peaks_x": int(peaks_x),
        "peaks_y": int(peaks_y),
        "kernel_kx": int(kx),
        "kernel_ky": int(ky),
    }
    return metrics, grid_lines

# ---------- ROI detection ----------
def _roi_from_ink(gray: np.ndarray) -> Tuple[List[Tuple[int, int, int, int]], np.ndarray, Dict[str, Any]]:
    g = _clahe(gray)
    b = _adaptive_bin_inv(g)
    opened = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)
    blur = cv2.GaussianBlur(opened, (7, 7), 0)
    _, blob = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    num, labels, stats, _ = cv2.connectedComponentsWithStats(blob, connectivity=8)
    H, W = gray.shape[:2]
    comps = []
    for i in range(1, num):
        x, y, w, h, area = stats[i]
        if area < (H * W) * 0.003:
            continue
        pad = int(max(8, min(W, H) * 0.01))
        x2 = max(0, x - pad)
        y2 = max(0, y - pad)
        w2 = min(W - x2, w + 2 * pad)
        h2 = min(H - y2, h + 2 * pad)
        comps.append((x2, y2, w2, h2, area))
    comps.sort(key=lambda t: t[4], reverse=True)
    rois = [(c[0], c[1], c[2], c[3]) for c in comps[:3]]
    meta = {"cc_total": int(num - 1), "cc_kept": int(len(rois))}
    return rois, b, meta

# ---------- OCR ----------
def _ocr_prep_from_bin(bin_inv: np.ndarray) -> np.ndarray:
    # Slight clean for OCR
    x = cv2.medianBlur(bin_inv, 3)
    x = cv2.morphologyEx(x, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)
    return x

def _tesseract_ocr(bin_inv: np.ndarray) -> Tuple[str, float]:
    if pytesseract is None:
        return "", 0.0
    img = 255 - bin_inv  # text dark on white
    config = (
        "--oem 1 "
        "--psm 6 "
        f"-c tessedit_char_whitelist={MATH_WHITELIST} "
        "-c preserve_interword_spaces=1"
    )
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=config, lang="eng")
    txt_parts, confs = [], []
    n = len(data.get("text", []))
    for i in range(n):
        t = (data["text"][i] or "").strip()
        c = data["conf"][i]
        try:
            c = float(c)
        except Exception:
            c = -1.0
        if t:
            txt_parts.append(t)
        if c >= 0:
            confs.append(c / 100.0)
    text = " ".join(txt_parts).strip()
    conf = float(np.mean(confs)) if confs else 0.0
    return text, conf

def _math_kpi(text: str) -> Tuple[int, int, int, float]:
    digits = len(re.findall(r"\d", text))
    ops = len(re.findall(r"[+\-*/xX^:]", text))
    eq = text.count("=")
    score = 0.0
    score += min(1.0, digits / 20.0) * 0.5
    score += min(1.0, ops / 10.0) * 0.3
    score += min(1.0, eq / 3.0) * 0.2
    return digits, ops, eq, float(min(1.0, score))

# ---------- Grid Kill Level-2 (Branch D) ----------
def _grid_kill_D_binary_subtract(gray: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Level-2 strategy:
      1) bin_inv = adaptive binarize (ink+grid=255)
      2) grid_lines = morphology open (horiz/vert)
      3) protect strokes: thick components mask (close + dilate)
      4) grid_mask_final = grid_lines AND NOT protect
      5) bin_clean = bin_inv AND NOT dilated(grid_mask_final)
    Returns:
      bin_inv, grid_mask_final, bin_clean, info
    """
    t0 = time.time()
    g = _clahe(gray)
    bin_inv = _adaptive_bin_inv(g)

    H, W = bin_inv.shape[:2]
    kx = max(21, W // 50)
    ky = max(21, H // 50)

    horiz = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1)), iterations=1)
    vert  = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky)), iterations=1)
    grid_lines = cv2.bitwise_or(horiz, vert)

    # Stroke protection: make “ink blobs” thicker so we don't delete digits crossing lines
    protect = cv2.morphologyEx(bin_inv, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)), iterations=1)
    protect = cv2.dilate(protect, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)

    grid_mask_final = cv2.bitwise_and(grid_lines, cv2.bitwise_not(protect))

    # Dilate grid mask slightly for safer removal
    grid_mask_d = cv2.dilate(grid_mask_final, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    bin_clean = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid_mask_d))

    # Post clean
    bin_clean = cv2.morphologyEx(bin_clean, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)

    info = {
        "kx": int(kx), "ky": int(ky),
        "ms": float((time.time() - t0) * 1000.0),
        "grid_pixels": int(np.count_nonzero(grid_mask_final)),
    }
    return bin_inv, grid_mask_final, bin_clean, info

# ---------- Decision ----------
def _decision(metrics: Dict[str, Any], peaks: int, ocr_conf: float, digits: int, ops: int) -> str:
    # Dense route: based on normalized grid ratio (stable even if raw varies)
    if metrics["grid_ratio_norm"] >= 0.75 or (metrics["grid_ratio_raw"] >= 0.14 and metrics["grid_periodicity"] >= 0.50):
        return "OLY_DENSE_ROUTE_4V10"

    # PASS HARD/SOFT
    if ocr_conf >= PASS_HARD_CONF and digits >= 8 and ops >= 3 and (peaks >= 10):
        return "PASS_HARD"
    if ocr_conf >= PASS_SOFT_CONF and digits >= 6 and ops >= 2 and (peaks >= 8):
        return "PASS_SOFT"

    # RECAPTURE
    if metrics["grid_ratio_norm"] < 0.25 and ocr_conf < 0.02 and digits < 3:
        return "RECAPTURE"

    return "OLY_DENSE_ROUTE_4V10"

def process_image(img_path: str, out_dir: str = "output", max_rois: int = 3) -> Dict[str, Any]:
    _ensure_dir(out_dir)
    dbg_dir = os.path.join(out_dir, "debug_images")
    _ensure_dir(dbg_dir)

    img_bgr = _read_bgr(img_path)
    base = os.path.basename(img_path)

    gray_full = _to_gray(img_bgr)
    rois, ink_mask_full, roi_meta = _roi_from_ink(gray_full)
    roi_list = rois if rois else [(0, 0, img_bgr.shape[1], img_bgr.shape[0])]

    # ROI overlay debug
    overlay = img_bgr.copy()
    for (x, y, w, h) in roi_list[:max_rois]:
        cv2.rectangle(overlay, (x, y), (x + w, y + h), (0, 0, 255), 2)
    overlay_path = os.path.join(dbg_dir, f"{base}__roi_overlay.png")
    _save_image(overlay_path, overlay)

    best: Optional[Dict[str, Any]] = None

    for ridx, (x, y, w, h) in enumerate(roi_list[:max_rois]):
        roi_bgr = img_bgr[y:y + h, x:x + w].copy()
        roi_gray = _to_gray(roi_bgr)

        # grid metrics (for routing + logs)
        metrics, grid_lines_mask = _grid_metrics(roi_gray)

        # peaks on grid lines projection
        proj_y = grid_lines_mask.sum(axis=1).astype(np.float32)
        peaks = _projection_peaks(proj_y, thr=0.28)

        # Branch D: binary subtract
        bin_inv, grid_mask2, bin_clean, infoD = _grid_kill_D_binary_subtract(roi_gray)

        # Save debug
        p_bin = os.path.join(dbg_dir, f"{base}__roi{ridx+1}__D__bininv.png")
        p_gm  = os.path.join(dbg_dir, f"{base}__roi{ridx+1}__D__gridmask2.png")
        p_bc  = os.path.join(dbg_dir, f"{base}__roi{ridx+1}__D__binclean.png")
        _save_image(p_bin, bin_inv)
        _save_image(p_gm, grid_mask2)
        _save_image(p_bc, bin_clean)

        # OCR input
        ocr_in = _ocr_prep_from_bin(bin_clean)
        p_ocr = os.path.join(dbg_dir, f"{base}__roi{ridx+1}__D__ocrin.png")
        _save_image(p_ocr, ocr_in)

        text, ocr_conf = _tesseract_ocr(ocr_in)
        digits, ops, eq, math_score = _math_kpi(text)

        decision = _decision(metrics, peaks, ocr_conf, digits, ops)

        entry = {
            "image_name": base,
            "roi_index": ridx + 1,
            "roi_xywh": [int(x), int(y), int(w), int(h)],
            "branch": "D",
            "grid_ratio_raw": float(metrics["grid_ratio_raw"]),
            "grid_ratio_norm": float(metrics["grid_ratio_norm"]),
            "grid_periodicity": float(metrics["grid_periodicity"]),
            "peaks_count": int(peaks),
            "ink_ratio": float(_ink_ratio(bin_inv)),
            "ocr_conf": float(ocr_conf),
            "digits": int(digits),
            "ops": int(ops),
            "eq": int(eq),
            "math_score": float(math_score),
            "decision": decision,
            "text": text[:4000],
            "meta": {
                "grid_metrics": metrics,
                "roi_meta": roi_meta,
                "branch_info": infoD,
                "proj_y_sample": proj_y[:200].astype(int).tolist(),  # quick view
            },
            "paths": {
                "roi_overlay": overlay_path,
                "bin_inv": p_bin,
                "grid_mask2": p_gm,
                "bin_clean": p_bc,
                "ocr_in": p_ocr,
            }
        }

        # Ranking: PASS_HARD > PASS_SOFT > others, then higher conf
        def rank(e: Dict[str, Any]) -> Tuple[int, float, float]:
            pri = 3
            if e["decision"] == "PASS_HARD":
                pri = 0
            elif e["decision"] == "PASS_SOFT":
                pri = 1
            elif e["decision"] == "OLY_DENSE_ROUTE_4V10":
                pri = 2
            return (pri, -e["ocr_conf"], -e["math_score"])

        if best is None or rank(entry) < rank(best):
            best = entry

        if best and best["decision"] == "PASS_HARD":
            break

    return best if best is not None else {"image_name": base, "decision": "ERROR_NO_CANDIDATE"}

def write_json(path: str, obj: Any) -> None:
    _ensure_dir(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

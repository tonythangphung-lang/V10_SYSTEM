"""
engine_kmd_v3.py — KAITO MAD DRILL (KMD) v3 FIX (NO matplotlib)
Implements 5 fixes:
1) grid_ratio calibration (morphology line-energy + periodicity peaks)
2) auto-branch by ink color + grid type
3) ROI-first processing (1–3 ROIs)
4) PASS_HARD vs PASS_SOFT decision
5) richer debug: ROI overlay + peaks plot (generated with OpenCV) + branch outputs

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


def _clahe(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)


def _unsharp(gray: np.ndarray) -> np.ndarray:
    blur = cv2.GaussianBlur(gray, (0, 0), 1.2)
    return cv2.addWeighted(gray, 1.6, blur, -0.6, 0)


def _adaptive_bin_inv(gray: np.ndarray) -> np.ndarray:
    # ink/grid = 255 on black background
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    b = cv2.adaptiveThreshold(
        g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV, 35, 10
    )
    return b


def _ink_ratio(bin_inv: np.ndarray) -> float:
    return float(np.count_nonzero(bin_inv) / bin_inv.size)


def _projection_peaks(signal: np.ndarray, thr: float = 0.35) -> int:
    if signal.size == 0 or signal.max() <= 0:
        return 0
    s = signal.astype(np.float32)
    s = s / (s.max() + 1e-6)
    peaks = 0
    for i in range(1, len(s) - 1):
        if s[i] > thr and s[i] > s[i - 1] and s[i] > s[i + 1]:
            peaks += 1
    return int(peaks)


def _grid_ratio_calibrated(gray: np.ndarray) -> Tuple[float, Dict[str, Any]]:
    """
    Calibrated grid_ratio in 0..1 based on:
    - line_energy_ratio: extract horizontal + vertical thin lines via morphology
    - periodicity: projection peak density (grid tends to create regular peaks)
    """
    g = _clahe(gray)
    b = _adaptive_bin_inv(g)  # ink+grid are white

    h, w = b.shape[:2]
    kx = max(15, w // 60)
    ky = max(15, h // 60)

    horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1))
    vert_kernel  = cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky))

    horiz = cv2.morphologyEx(b, cv2.MORPH_OPEN, horiz_kernel, iterations=1)
    vert  = cv2.morphologyEx(b, cv2.MORPH_OPEN, vert_kernel, iterations=1)

    lines = cv2.bitwise_or(horiz, vert)
    line_energy = float(np.count_nonzero(lines) / lines.size)  # 0..1

    proj_y = lines.sum(axis=1).astype(np.float32)
    proj_x = lines.sum(axis=0).astype(np.float32)
    peaks_y = _projection_peaks(proj_y, thr=0.25)
    peaks_x = _projection_peaks(proj_x, thr=0.25)

    periodicity = min(1.0, (peaks_x + peaks_y) / 80.0)
    grid_ratio = float(np.clip(0.7 * line_energy + 0.3 * periodicity, 0.0, 1.0))

    meta = {
        "line_energy_ratio": line_energy,
        "grid_periodicity": periodicity,
        "peaks_x": int(peaks_x),
        "peaks_y": int(peaks_y),
        "kernel_kx": int(kx),
        "kernel_ky": int(ky),
    }
    return grid_ratio, meta


def _ink_color_hint(img_bgr: np.ndarray, ink_mask: np.ndarray) -> Dict[str, Any]:
    """
    Detect ink hue tendency in HSV using ink_mask.
    Returns:
      - ink_is_purple_blue: bool
      - hue_deg_mean, sat_mean
    """
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    m = ink_mask > 0
    if int(m.sum()) < 500:
        return {"ink_is_purple_blue": False, "hue_deg_mean": None, "sat_mean": None, "ink_pixels": int(m.sum())}

    H = hsv[:, :, 0][m].astype(np.float32)  # 0..179
    S = hsv[:, :, 1][m].astype(np.float32)
    hue_deg = (H * 2.0) % 360.0
    hue_mean = float(np.mean(hue_deg))
    sat_mean = float(np.mean(S))

    # broad heuristic bins for blue/purple
    purple_blue = ((170.0 <= hue_mean <= 330.0) and sat_mean >= 35.0)

    return {
        "ink_is_purple_blue": bool(purple_blue),
        "hue_deg_mean": hue_mean,
        "sat_mean": sat_mean,
        "ink_pixels": int(m.sum())
    }


def _roi_from_ink(gray: np.ndarray) -> Tuple[List[Tuple[int, int, int, int]], np.ndarray, Dict[str, Any]]:
    """
    ROI detection:
      - binarize (ink+grid)
      - mild opening
      - connected components
      - return up to 3 ROIs
    """
    g = _clahe(gray)
    b = _adaptive_bin_inv(g)

    opened = cv2.morphologyEx(
        b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1
    )
    blur = cv2.GaussianBlur(opened, (7, 7), 0)
    _, blob = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    num, labels, stats, _ = cv2.connectedComponentsWithStats(blob, connectivity=8)

    comps = []
    H, W = gray.shape[:2]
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


def _draw_signal_plot(signal: np.ndarray, out_path: str, title: str = "") -> None:
    """
    Create a simple plot image using OpenCV (no matplotlib).
    """
    if signal.size == 0:
        return
    sig = signal.astype(np.float32)
    sig = sig - sig.min()
    if sig.max() > 0:
        sig = sig / sig.max()

    W = 900
    H = 260
    img = np.full((H, W, 3), 255, dtype=np.uint8)

    # axis
    cv2.line(img, (30, H - 30), (W - 10, H - 30), (0, 0, 0), 1)
    cv2.line(img, (30, 10), (30, H - 30), (0, 0, 0), 1)

    n = len(sig)
    xs = np.linspace(30, W - 10, n).astype(np.int32)
    ys = (H - 30 - (sig * (H - 50))).astype(np.int32)

    pts = np.stack([xs, ys], axis=1).reshape(-1, 1, 2)
    cv2.polylines(img, [pts], isClosed=False, color=(0, 0, 0), thickness=1)

    if title:
        cv2.putText(img, title[:60], (35, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1, cv2.LINE_AA)

    _save_image(out_path, img)


def _grid_mask_geometry(gray: np.ndarray) -> np.ndarray:
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 60, 140)
    h, w = gray.shape[:2]
    lines = cv2.HoughLinesP(
        edges, 1, np.pi / 180, threshold=140,
        minLineLength=max(40, min(h, w) // 10),
        maxLineGap=2
    )
    mask = np.zeros_like(gray)
    if lines is None:
        return mask
    for x1, y1, x2, y2 in lines.reshape(-1, 4):
        dx, dy = x2 - x1, y2 - y1
        ang = abs(math.degrees(math.atan2(dy, dx + 1e-9)))
        ang = min(ang, 180 - ang)
        if ang < 7 or abs(ang - 90) < 7:
            cv2.line(mask, (x1, y1), (x2, y2), 255, 1)
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return mask


def _grid_kill_A(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    t0 = time.time()
    gray = _to_gray(img_bgr)
    grid_mask = _grid_mask_geometry(gray)

    bin_ink = _adaptive_bin_inv(_clahe(gray))
    protect = cv2.dilate(bin_ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), 1)
    grid_mask2 = cv2.bitwise_and(grid_mask, cv2.bitwise_not(protect))

    nogrid = cv2.inpaint(img_bgr, grid_mask2, 3, cv2.INPAINT_TELEA)
    return nogrid, grid_mask2, {"ms": (time.time() - t0) * 1000.0}


def _grid_kill_B(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    t0 = time.time()
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L = _clahe(lab[:, :, 0])

    inv = cv2.bitwise_not(L)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    opened = cv2.morphologyEx(inv, cv2.MORPH_OPEN, kernel, iterations=1)
    out = cv2.bitwise_not(opened)

    nogrid = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)
    diff = cv2.absdiff(L, out)
    _, grid_mask = cv2.threshold(diff, 20, 255, cv2.THRESH_BINARY)
    return nogrid, grid_mask, {"best_channel": "LAB.L", "ms": (time.time() - t0) * 1000.0}


def _grid_kill_C(img_bgr: np.ndarray, notches: int = 20, notch_r: int = 9) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    t0 = time.time()
    gray = _to_gray(img_bgr)
    g = _clahe(gray)

    f = np.fft.fft2(g)
    fshift = np.fft.fftshift(f)
    h, w = g.shape
    mag = np.log1p(np.abs(fshift))

    cy, cx = h // 2, w // 2
    mag2 = mag.copy()
    rr = min(h, w) // 20
    mag2[cy - rr:cy + rr, cx - rr:cx + rr] = 0

    flat = mag2.ravel()
    idx = np.argpartition(flat, -notches)[-notches:]
    coords = [np.unravel_index(i, mag2.shape) for i in idx]

    mask = np.ones_like(g, dtype=np.float32)
    for (y, x) in coords:
        cv2.circle(mask, (int(x), int(y)), notch_r, 0, -1)
    for (y, x) in coords:
        my, mx = (2 * cy - y), (2 * cx - x)
        if 0 <= my < h and 0 <= mx < w:
            cv2.circle(mask, (int(mx), int(my)), notch_r, 0, -1)

    fshift2 = fshift * mask
    img_back = np.fft.ifft2(np.fft.ifftshift(fshift2))
    img_back = np.real(img_back)
    img_back = np.clip(img_back, 0, 255).astype(np.uint8)

    nogrid = cv2.cvtColor(img_back, cv2.COLOR_GRAY2BGR)
    diff = cv2.absdiff(g, img_back)
    _, grid_mask = cv2.threshold(diff, 18, 255, cv2.THRESH_BINARY)

    return nogrid, grid_mask, {"notches": notches, "notch_r": notch_r, "ms": (time.time() - t0) * 1000.0}


def _ocr_prep(gray: np.ndarray) -> np.ndarray:
    g = _clahe(gray)
    g = _unsharp(g)
    g = cv2.resize(g, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
    b = _adaptive_bin_inv(g)
    b = cv2.medianBlur(b, 3)
    return b


def _tesseract_ocr(bin_inv: np.ndarray) -> Tuple[str, float]:
    if pytesseract is None:
        return "", 0.0

    img = 255 - bin_inv
    config = (
        "--oem 1 "
        "--psm 6 "
        f"-c tessedit_char_whitelist={MATH_WHITELIST} "
        "-c preserve_interword_spaces=1"
    )
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=config, lang="eng")

    txt_parts: List[str] = []
    confs: List[float] = []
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


def _line_peaks_from_gray(gray: np.ndarray) -> Tuple[int, np.ndarray]:
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 60, 140)
    proj = edges.sum(axis=1).astype(np.float32)
    peaks = _projection_peaks(proj, thr=0.35)
    return peaks, proj


def _decision(grid_ratio: float, line_energy: float, periodicity: float,
              peaks: int, ocr_conf: float, digits: int, ops: int) -> str:
    # DENSE ROUTE
    if grid_ratio >= 0.78 or (line_energy >= 0.12 and periodicity >= 0.55):
        return "OLY_DENSE_ROUTE_4V10"

    # PASS HARD/SOFT
    if ocr_conf >= PASS_HARD_CONF and digits >= 8 and ops >= 3 and peaks > 10:
        return "PASS_HARD"
    if ocr_conf >= PASS_SOFT_CONF and digits >= 6 and ops >= 2 and peaks > 8:
        return "PASS_SOFT"

    if grid_ratio < 0.25 and ocr_conf < 0.02 and digits < 3:
        return "RECAPTURE"

    return "OLY_DENSE_ROUTE_4V10"


def _auto_branch_order(ink_is_purple_blue: bool, grid_ratio: float, periodicity: float, line_energy: float) -> Tuple[str, ...]:
    order: List[str] = []
    if ink_is_purple_blue and grid_ratio >= 0.6:
        order.append("B")
    if periodicity >= 0.55 and grid_ratio >= 0.6:
        order.append("C")
    if line_energy >= 0.08 and grid_ratio >= 0.45:
        order.append("A")
    for b in ("A", "B", "C"):
        if b not in order:
            order.append(b)
    return tuple(order)


def process_image(img_path: str, out_dir: str = "output", auto: bool = True, max_rois: int = 3) -> Dict[str, Any]:
    _ensure_dir(out_dir)
    dbg_dir = os.path.join(out_dir, "debug_images")
    _ensure_dir(dbg_dir)

    img_bgr = _read_bgr(img_path)
    base = os.path.basename(img_path)

    gray_full = _to_gray(img_bgr)
    rois, ink_mask_full, roi_meta = _roi_from_ink(gray_full)

    overlay = img_bgr.copy()
    for (x, y, w, h) in rois:
        cv2.rectangle(overlay, (x, y), (x + w, y + h), (0, 0, 255), 2)
    overlay_path = os.path.join(dbg_dir, f"{base}__roi_overlay.png")
    _save_image(overlay_path, overlay)

    ink_hint = _ink_color_hint(img_bgr, ink_mask_full)

    roi_list = rois if rois else [(0, 0, img_bgr.shape[1], img_bgr.shape[0])]
    candidates: List[Dict[str, Any]] = []

    for ridx, (x, y, w, h) in enumerate(roi_list[:max_rois]):
        roi_bgr = img_bgr[y:y + h, x:x + w].copy()
        roi_gray = _to_gray(roi_bgr)

        grid_ratio, gmeta = _grid_ratio_calibrated(roi_gray)
        line_energy = float(gmeta["line_energy_ratio"])
        periodicity = float(gmeta["grid_periodicity"])

        peaks, proj = _line_peaks_from_gray(roi_gray)
        peaks_plot_path = os.path.join(dbg_dir, f"{base}__roi{ridx+1}__peaks_plot.png")
        _draw_signal_plot(proj, peaks_plot_path, title=f"{base} roi{ridx+1} proj")

        branch_order = _auto_branch_order(bool(ink_hint.get("ink_is_purple_blue")), grid_ratio, periodicity, line_energy)

        best_roi: Optional[Dict[str, Any]] = None

        for br in branch_order:
            t0 = time.time()

            if br == "A":
                nogrid, grid_mask, brinfo = _grid_kill_A(roi_bgr)
            elif br == "B":
                nogrid, grid_mask, brinfo = _grid_kill_B(roi_bgr)
            elif br == "C":
                nogrid, grid_mask, brinfo = _grid_kill_C(roi_bgr)
            else:
                continue

            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__nogrid.png"), nogrid)
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__gridmask.png"), grid_mask)

            gray = _to_gray(nogrid)
            bin_inv = _ocr_prep(gray)
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__binink.png"), bin_inv)

            ink_ratio = _ink_ratio(bin_inv)
            text, ocr_conf = _tesseract_ocr(bin_inv)
            digits, ops, eq, math_score = _math_kpi(text)

            decision = _decision(grid_ratio, line_energy, periodicity, peaks, ocr_conf, digits, ops)

            entry = {
                "image_name": base,
                "roi_index": ridx + 1,
                "roi_xywh": [int(x), int(y), int(w), int(h)],
                "branch": br,
                "grid_ratio": float(grid_ratio),
                "grid_line_energy": float(line_energy),
                "grid_periodicity": float(periodicity),
                "ink_ratio": float(ink_ratio),
                "peaks_count": int(peaks),
                "ocr_conf": float(ocr_conf),
                "digits": int(digits),
                "ops": int(ops),
                "eq": int(eq),
                "math_score": float(math_score),
                "decision": decision,
                "text": text[:4000],
                "meta": {
                    "grid_meta": gmeta,
                    "roi_meta": roi_meta,
                    "ink_hint": ink_hint,
                    "branch_order": branch_order,
                    "branch_info": brinfo,
                },
                "paths": {
                    "roi_overlay": overlay_path,
                    "peaks_plot": peaks_plot_path,
                },
                "timing_ms": {"total_ms": (time.time() - t0) * 1000.0}
            }

            def rank(e: Dict[str, Any]) -> Tuple[int, float, float]:
                pri = 3
                if e["decision"] == "PASS_HARD":
                    pri = 0
                elif e["decision"] == "PASS_SOFT":
                    pri = 1
                elif e["decision"] == "OLY_DENSE_ROUTE_4V10":
                    pri = 2
                return (pri, -e["math_score"], -e["ocr_conf"])

            if best_roi is None or rank(entry) < rank(best_roi):
                best_roi = entry

            if entry["decision"] == "PASS_HARD":
                break

        if best_roi is not None:
            candidates.append(best_roi)

    def rank_global(e: Dict[str, Any]) -> Tuple[int, float, float]:
        pri = 3
        if e["decision"] == "PASS_HARD":
            pri = 0
        elif e["decision"] == "PASS_SOFT":
            pri = 1
        elif e["decision"] == "OLY_DENSE_ROUTE_4V10":
            pri = 2
        return (pri, -e["math_score"], -e["ocr_conf"])

    if not candidates:
        return {"image_name": base, "decision": "ERROR_NO_CANDIDATE"}

    best = min(candidates, key=rank_global)
    return best


def write_json(path: str, obj: Any) -> None:
    _ensure_dir(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

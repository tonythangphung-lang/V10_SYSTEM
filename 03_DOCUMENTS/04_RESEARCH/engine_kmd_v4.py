# engine_kmd_v4.py — KMD Grid Kill Level 2 (no matplotlib)
# - Calibrated grid_ratio (morph line-energy + periodicity)
# - ROI-first (1–3 ROIs)
# - Auto-branch by ink color + grid type
# - PASS_HARD / PASS_SOFT
# - GridKill Level2: subtract grid mask from bin image (protect strokes)
# - Debug: ROI overlay, peaks plot (opencv), per-branch outputs, bin_clean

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
        raise RuntimeError(f"Encode failed: {path}")
    buf.tofile(path)


def _to_gray(bgr: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)


def _clahe(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)


def _unsharp(gray: np.ndarray) -> np.ndarray:
    blur = cv2.GaussianBlur(gray, (0, 0), 1.2)
    return cv2.addWeighted(gray, 1.6, blur, -0.6, 0)


def _adaptive_bin_inv(gray: np.ndarray) -> np.ndarray:
    # THRESH_BINARY_INV: ink/grid are white(255)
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


def _draw_peaks_plot(signal: np.ndarray, out_path: str, w: int = 900, h: int = 220) -> None:
    # Simple opencv plot: white background, black polyline
    sig = signal.astype(np.float32)
    if sig.size <= 2:
        img = np.full((h, w, 3), 255, dtype=np.uint8)
        _save_image(out_path, img)
        return

    sig = sig - sig.min()
    if sig.max() > 0:
        sig = sig / sig.max()
    xs = np.linspace(0, w - 1, num=sig.size).astype(np.int32)
    ys = (h - 1 - (sig * (h - 20))).astype(np.int32)
    pts = np.stack([xs, ys], axis=1).reshape(-1, 1, 2)

    img = np.full((h, w, 3), 255, dtype=np.uint8)
    cv2.polylines(img, [pts], isClosed=False, color=(0, 0, 0), thickness=1)
    _save_image(out_path, img)


def _grid_ratio_calibrated(gray: np.ndarray) -> Tuple[float, Dict[str, Any]]:
    g = _clahe(gray)
    b = _adaptive_bin_inv(g)

    H, W = b.shape[:2]
    kx = max(15, W // 60)
    ky = max(15, H // 60)

    horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1))
    vert_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky))

    horiz = cv2.morphologyEx(b, cv2.MORPH_OPEN, horiz_kernel, iterations=1)
    vert = cv2.morphologyEx(b, cv2.MORPH_OPEN, vert_kernel, iterations=1)
    lines = cv2.bitwise_or(horiz, vert)

    line_energy = float(np.count_nonzero(lines) / lines.size)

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


def _roi_from_ink(gray: np.ndarray) -> Tuple[List[Tuple[int, int, int, int]], np.ndarray, Dict[str, Any]]:
    g = _clahe(gray)
    b = _adaptive_bin_inv(g)

    opened = cv2.morphologyEx(
        b, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)),
        iterations=1
    )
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


def _ink_color_hint(img_bgr: np.ndarray, ink_mask: np.ndarray) -> Dict[str, Any]:
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    m = ink_mask > 0
    if m.sum() < 500:
        return {"ink_is_purple_blue": False, "hue_deg_mean": None, "sat_mean": None, "ink_pixels": int(m.sum())}
    H = hsv[:, :, 0][m].astype(np.float32)
    S = hsv[:, :, 1][m].astype(np.float32)
    hue_deg = (H * 2.0) % 360.0
    hue_mean = float(np.mean(hue_deg))
    sat_mean = float(np.mean(S))

    purple_blue = ((hue_mean >= 170 and hue_mean <= 330) and sat_mean >= 35)
    return {
        "ink_is_purple_blue": bool(purple_blue),
        "hue_deg_mean": hue_mean,
        "sat_mean": sat_mean,
        "ink_pixels": int(m.sum())
    }


def _auto_branch_order(ink_is_purple_blue: bool, grid_ratio: float, periodicity: float, line_energy: float) -> Tuple[str, ...]:
    order: List[str] = []
    if ink_is_purple_blue and grid_ratio >= 0.60:
        order.append("B")
    if periodicity >= 0.55 and grid_ratio >= 0.60:
        order.append("C")
    if line_energy >= 0.08 and grid_ratio >= 0.45:
        order.append("A")
    for b in ("A", "B", "C"):
        if b not in order:
            order.append(b)
    return tuple(order)


def _grid_mask_geometry(gray: np.ndarray) -> np.ndarray:
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(g, 60, 140)
    H, W = gray.shape[:2]
    lines = cv2.HoughLinesP(
        edges, 1, np.pi / 180,
        threshold=140,
        minLineLength=max(40, min(H, W) // 10),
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
    protect = cv2.dilate(bin_ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)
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
    H, W = g.shape
    mag = np.log1p(np.abs(fshift))
    cy, cx = H // 2, W // 2
    mag2 = mag.copy()
    rr = min(H, W) // 20
    mag2[cy - rr:cy + rr, cx - rr:cx + rr] = 0
    flat = mag2.ravel()
    idx = np.argpartition(flat, -notches)[-notches:]
    coords = [np.unravel_index(i, mag2.shape) for i in idx]

    mask = np.ones_like(g, dtype=np.float32)
    for (y, x) in coords:
        cv2.circle(mask, (x, y), notch_r, 0, -1)
    for (y, x) in coords:
        my, mx = (2 * cy - y), (2 * cx - x)
        if 0 <= my < H and 0 <= mx < W:
            cv2.circle(mask, (mx, my), notch_r, 0, -1)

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
    b = _adaptive_bin_inv(g)          # ink/grid white
    b = cv2.medianBlur(b, 3)
    return b


def _tesseract_ocr(bin_inv: np.ndarray) -> Tuple[str, float]:
    if pytesseract is None:
        return "", 0.0
    img = 255 - bin_inv  # make ink dark on white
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


# -------------------------
# GRID KILL LEVEL 2 (KEY)
# -------------------------
def _extract_grid_mask_from_bin(bin_inv: np.ndarray) -> np.ndarray:
    """
    Extract grid lines from bin image using multi-scale morphology.
    bin_inv: ink+grid are white(255)
    Returns grid_mask (white where grid likely)
    """
    H, W = bin_inv.shape[:2]

    # Multi-scale kernels to catch different grid thickness
    kx1 = max(20, W // 55)
    ky1 = max(20, H // 55)
    kx2 = max(35, W // 40)
    ky2 = max(35, H // 40)

    def open_h(kx: int) -> np.ndarray:
        ker = cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1))
        return cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, ker, iterations=1)

    def open_v(ky: int) -> np.ndarray:
        ker = cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky))
        return cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, ker, iterations=1)

    horiz = cv2.bitwise_or(open_h(kx1), open_h(kx2))
    vert = cv2.bitwise_or(open_v(ky1), open_v(ky2))
    grid = cv2.bitwise_or(horiz, vert)

    # Thicken slightly
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid


def _protect_strokes(bin_inv: np.ndarray) -> np.ndarray:
    """
    Protect thick strokes so grid subtraction doesn't cut digits/ops.
    Heuristic: distance transform on bin_inv -> keep pixels far from background.
    """
    # bin_inv: ink white on black
    ink = (bin_inv > 0).astype(np.uint8) * 255
    dist = cv2.distanceTransform(ink, distanceType=cv2.DIST_L2, maskSize=3)
    # threshold: keep cores of strokes
    protect = (dist >= 1.6).astype(np.uint8) * 255
    protect = cv2.dilate(protect, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)
    return protect


def _grid_kill_level2(bin_inv: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Remove grid lines from bin image.
    Returns:
      - bin_clean (ink white, background black)
      - grid_mask
      - meta
    """
    t0 = time.time()
    grid_mask = _extract_grid_mask_from_bin(bin_inv)
    protect = _protect_strokes(bin_inv)

    # Do NOT remove pixels that are likely stroke cores
    grid_mask2 = cv2.bitwise_and(grid_mask, cv2.bitwise_not(protect))

    # Subtract grid
    bin_clean = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid_mask2))

    # Small closing to reconnect broken strokes
    bin_clean = cv2.morphologyEx(
        bin_clean, cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)),
        iterations=1
    )

    meta = {
        "grid_pixels": int(np.count_nonzero(grid_mask2)),
        "protect_pixels": int(np.count_nonzero(protect)),
        "ms": (time.time() - t0) * 1000.0
    }
    return bin_clean, grid_mask2, meta


def _decision(grid_ratio: float, line_energy: float, periodicity: float,
              peaks: int,
              ocr_conf: float, digits: int, ops: int) -> str:
    # Dense route: if grid truly extreme
    if grid_ratio >= 0.85 or (line_energy >= 0.14 and periodicity >= 0.60):
        return "OLY_DENSE_ROUTE_4V10"

    if ocr_conf >= PASS_HARD_CONF and digits >= 8 and ops >= 3 and peaks > 10:
        return "PASS_HARD"
    if ocr_conf >= PASS_SOFT_CONF and digits >= 6 and ops >= 2 and peaks > 8:
        return "PASS_SOFT"

    if grid_ratio < 0.25 and ocr_conf < 0.02 and digits < 3:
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

    # ROI overlay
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

        # peaks plot on edges projection (for debug)
        edges = cv2.Canny(cv2.GaussianBlur(roi_gray, (3, 3), 0), 60, 140)
        proj = edges.sum(axis=1).astype(np.float32)
        peaks = _projection_peaks(proj, thr=0.35)
        peaks_plot_path = os.path.join(dbg_dir, f"{base}__roi{ridx+1}__peaks_plot.png")
        _draw_peaks_plot(proj, peaks_plot_path)

        branch_order = _auto_branch_order(bool(ink_hint.get("ink_is_purple_blue")), grid_ratio, periodicity, line_energy)

        best_roi: Optional[Dict[str, Any]] = None

        for br in branch_order:
            t0 = time.time()
            if br == "A":
                nogrid, grid_mask_img, brinfo = _grid_kill_A(roi_bgr)
            elif br == "B":
                nogrid, grid_mask_img, brinfo = _grid_kill_B(roi_bgr)
            elif br == "C":
                nogrid, grid_mask_img, brinfo = _grid_kill_C(roi_bgr)
            else:
                continue

            # Save branch images
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__nogrid.png"), nogrid)
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__gridmask.png"), grid_mask_img)

            gray = _to_gray(nogrid)

            # OCR PREP
            bin_inv = _ocr_prep(gray)
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__binink.png"), bin_inv)

            # GRID KILL LEVEL 2 (NEW)
            bin_clean, grid_mask2, g2meta = _grid_kill_level2(bin_inv)
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__gridmask2.png"), grid_mask2)
            _save_image(os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__binclean.png"), bin_clean)

            # OCR before/after (log both)
            text0, conf0 = _tesseract_ocr(bin_inv)
            d0, o0, e0, s0 = _math_kpi(text0)

            text1, conf1 = _tesseract_ocr(bin_clean)
            d1, o1, e1, s1 = _math_kpi(text1)

            # choose better OCR (post-clean usually)
            if (s1, conf1) >= (s0, conf0):
                text, ocr_conf, digits, ops, eq, math_score = text1, conf1, d1, o1, e1, s1
                ocr_pick = "CLEAN"
            else:
                text, ocr_conf, digits, ops, eq, math_score = text0, conf0, d0, o0, e0, s0
                ocr_pick = "RAW"

            decision = _decision(grid_ratio, line_energy, periodicity, peaks, ocr_conf, digits, ops)

            entry = {
                "image_name": base,
                "roi_index": ridx + 1,
                "roi_xywh": [int(x), int(y), int(w), int(h)],
                "branch": br,
                "grid_ratio": float(grid_ratio),
                "grid_line_energy": float(line_energy),
                "grid_periodicity": float(periodicity),
                "ink_ratio": float(_ink_ratio(bin_inv)),
                "peaks_count": int(peaks),

                "ocr_pick": ocr_pick,
                "ocr_conf": float(ocr_conf),
                "digits": int(digits),
                "ops": int(ops),
                "eq": int(eq),
                "math_score": float(math_score),
                "decision": decision,

                "ocr_raw": {"conf": float(conf0), "digits": int(d0), "ops": int(o0), "eq": int(e0), "score": float(s0)},
                "ocr_clean": {"conf": float(conf1), "digits": int(d1), "ops": int(o1), "eq": int(e1), "score": float(s1)},
                "text": text[:4000],

                "meta": {
                    "grid_meta": gmeta,
                    "grid2_meta": g2meta,
                    "roi_meta": roi_meta,
                    "ink_hint": ink_hint,
                    "branch_order": branch_order,
                    "branch_info": brinfo,
                },
                "paths": {
                    "roi_overlay": overlay_path,
                    "peaks_plot": peaks_plot_path,
                    "nogrid": os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__nogrid.png"),
                    "grid_mask": os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__gridmask.png"),
                    "bin_ink": os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__binink.png"),
                    "grid_mask2": os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__gridmask2.png"),
                    "bin_clean": os.path.join(dbg_dir, f"{base}__roi{ridx+1}__AUTO__{br}__binclean.png"),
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

    best = min(candidates, key=rank_global) if candidates else {"image_name": base, "decision": "ERROR_NO_CANDIDATE"}
    return best


def write_json(path: str, obj: Any) -> None:
    _ensure_dir(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

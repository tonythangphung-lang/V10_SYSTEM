# engine_kmd_v5.py
# KMD_v5 - Grid Kill cấp 2 (no matplotlib)
# Requires: opencv-python, numpy, pytesseract
from __future__ import annotations

import os, json, time, math
from typing import Any, Dict, List, Tuple, Optional

import cv2
import numpy as np

try:
    import pytesseract
except Exception:
    pytesseract = None


# =========================
# Utils
# =========================
def write_json(path: str, obj: Any) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def _now_ms() -> float:
    return time.time() * 1000.0

def _clamp(x: float, a: float, b: float) -> float:
    return max(a, min(b, x))

def _sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


# =========================
# Ink detect + ROI (giữ của v4 nhưng làm chắc hơn)
# =========================
def _ink_hint_bgr(img_bgr: np.ndarray) -> Dict[str, Any]:
    # robust hơn: dựa vào "blue dominance" + saturation đủ
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    # ink pixels: darker than background
    ink_mask = (v < 220).astype(np.uint8)

    # blue dominance heuristic
    b, g, r = cv2.split(img_bgr)
    blue_dom = (b.astype(np.int16) - r.astype(np.int16))  # >0 means blue-ish
    blue_score = float(np.mean(blue_dom[ink_mask > 0])) if np.any(ink_mask) else 0.0
    sat_mean = float(np.mean(s[ink_mask > 0])) if np.any(ink_mask) else 0.0

    # purple/blue if blue_score positive and saturation not too tiny
    ink_is_purple_blue = (blue_score > 8.0 and sat_mean > 12.0)

    return {
        "ink_is_purple_blue": bool(ink_is_purple_blue),
        "blue_score_mean": blue_score,
        "sat_mean": sat_mean,
        "ink_pixels": int(np.sum(ink_mask > 0)),
    }

def _binarize_ink(img_bgr: np.ndarray, mode: str = "AUTO") -> Tuple[np.ndarray, Dict[str, Any]]:
    # produce bin_ink: white ink strokes on black background (255 = ink)
    # AUTO chooses best among gray and LAB.L and HSV.V
    meta = {}
    if mode == "LAB":
        lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
        L, A, B = cv2.split(lab)
        ch = L
        meta["channel"] = "LAB.L"
    elif mode == "HSV":
        hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
        H, S, V = cv2.split(hsv)
        ch = V
        meta["channel"] = "HSV.V"
    else:
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        meta["channel"] = "GRAY"
        ch = gray

    # adaptive threshold
    ch_blur = cv2.GaussianBlur(ch, (3, 3), 0)
    bin_inv = cv2.adaptiveThreshold(
        ch_blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV,
        25, 9
    )
    # clean small noise
    bin_inv = cv2.medianBlur(bin_inv, 3)

    # ink_ratio quick
    ink_ratio = float(np.mean(bin_inv > 0))
    meta["ink_ratio"] = ink_ratio
    return bin_inv, meta

def _find_rois(img_bgr: np.ndarray, max_rois: int = 3) -> Tuple[List[Tuple[int,int,int,int]], Dict[str, Any]]:
    # Find 1-3 big ink blobs; return ROIs (x,y,w,h)
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    # emphasize ink
    thr = cv2.adaptiveThreshold(
        cv2.GaussianBlur(gray, (3,3), 0),
        255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, 9
    )
    # close to merge strokes into blocks
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (21, 21))
    blob = cv2.morphologyEx(thr, cv2.MORPH_CLOSE, k, iterations=2)

    cc, labels, stats, _ = cv2.connectedComponentsWithStats(blob, connectivity=8)
    # stats: [x,y,w,h,area]
    candidates = []
    for i in range(1, cc):
        x, y, w, h, a = stats[i]
        if a < 6000:
            continue
        # ignore super thin
        if w < 120 or h < 120:
            continue
        candidates.append((a, x, y, w, h))

    candidates.sort(reverse=True, key=lambda t: t[0])
    rois = []
    kept = 0
    H, W = gray.shape[:2]
    for a, x, y, w, h in candidates:
        # pad
        pad = 20
        x0 = max(0, x - pad); y0 = max(0, y - pad)
        x1 = min(W, x + w + pad); y1 = min(H, y + h + pad)
        rois.append((x0, y0, x1-x0, y1-y0))
        kept += 1
        if kept >= max_rois:
            break

    # fallback: full page
    if not rois:
        rois = [(0, 0, W, H)]

    return rois, {"cc_total": int(cc-1), "cc_kept": int(len(rois))}


# =========================
# Grid metrics v2 (morph line extract + map 0.03..0.12)
# =========================
def _extract_grid_lines(bin_ink: np.ndarray) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Input bin_ink: 255 = ink + grid (white), 0 = background
    Goal: detect long horizontal/vertical lines typical of grid, independent of handwriting
    """
    H, W = bin_ink.shape[:2]

    # horizontal lines
    kx = max(25, W // 40)   # adaptive
    ky = max(25, H // 40)

    kh = cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1))
    kv = cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky))

    hor = cv2.morphologyEx(bin_ink, cv2.MORPH_OPEN, kh, iterations=1)
    ver = cv2.morphologyEx(bin_ink, cv2.MORPH_OPEN, kv, iterations=1)

    grid = cv2.bitwise_or(hor, ver)
    meta = {"kx": int(kx), "ky": int(ky)}
    return grid, meta

def _grid_metrics_v2(img_bgr: np.ndarray, bin_ink: np.ndarray) -> Dict[str, Any]:
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    line_energy_ratio = float((np.mean(np.abs(gx)) + np.mean(np.abs(gy))) / 255.0)

    grid_mask, km = _extract_grid_lines(bin_ink)
    grid_pixels = int(np.sum(grid_mask > 0))
    area = int(bin_ink.shape[0] * bin_ink.shape[1])
    grid_density = grid_pixels / max(1, area)  # 0..1

    # Map raw -> 0.03..0.12
    # Heuristic: light paper => density ~0.02-0.05 ; dense o-ly => 0.08-0.20
    # We compress by sigmoid to land in 0.03..0.12
    raw = 0.65 * grid_density + 0.35 * line_energy_ratio
    s = _sigmoid((raw - 0.06) / 0.02)  # center at 0.06
    grid_ratio = 0.03 + 0.09 * s       # => [0.03..0.12]

    # Peaks_count from projections (for debug + sanity)
    proj_x = np.mean(bin_ink > 0, axis=0).astype(np.float32)
    proj_y = np.mean(bin_ink > 0, axis=1).astype(np.float32)
    peaks_x = int(np.sum(proj_x > (np.mean(proj_x) + 1.2*np.std(proj_x))))
    peaks_y = int(np.sum(proj_y > (np.mean(proj_y) + 1.2*np.std(proj_y))))
    peaks_count = int(peaks_x + peaks_y)

    # "dense" decision with multiple signals (no periodicity-1.0 trap)
    dense_score = 0.0
    dense_score += 1.0 if grid_density > 0.07 else 0.0
    dense_score += 1.0 if grid_density > 0.11 else 0.0
    dense_score += 1.0 if peaks_count > 60 else 0.0
    dense_score += 1.0 if grid_ratio > 0.095 else 0.0

    is_dense = dense_score >= 2.0

    return {
        "grid_ratio": float(grid_ratio),
        "grid_density": float(grid_density),
        "line_energy_ratio": float(line_energy_ratio),
        "peaks_count": int(peaks_count),
        "grid_pixels": int(grid_pixels),
        "area": int(area),
        "is_dense": bool(is_dense),
        "dense_score": float(dense_score),
        "kernel_kx": km["kx"],
        "kernel_ky": km["ky"],
    }


# =========================
# Grid kill A2 (2-pass line remove + inpaint with protect mask)
# =========================
def _gridkill_A2(img_bgr: np.ndarray, bin_ink: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    returns: nogrid_bgr, grid_mask, grid_mask2, meta
    """
    t0 = _now_ms()
    H, W = bin_ink.shape[:2]

    # grid candidates from long-line extraction (pass1)
    grid1, km1 = _extract_grid_lines(bin_ink)

    # pass2: shorter kernel to catch thin residual lines
    kh2 = cv2.getStructuringElement(cv2.MORPH_RECT, (max(15, W//70), 1))
    kv2 = cv2.getStructuringElement(cv2.MORPH_RECT, (1, max(15, H//70)))
    hor2 = cv2.morphologyEx(bin_ink, cv2.MORPH_OPEN, kh2, iterations=1)
    ver2 = cv2.morphologyEx(bin_ink, cv2.MORPH_OPEN, kv2, iterations=1)
    grid2 = cv2.bitwise_or(hor2, ver2)

    grid_mask = cv2.bitwise_or(grid1, grid2)

    # protect ink strokes (dilate) - preserve handwriting
    protect = cv2.dilate(bin_ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3)), iterations=1)
    protect2 = cv2.dilate(bin_ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5)), iterations=1)

    # inpaint mask only where grid & not protect
    mask1 = cv2.bitwise_and(grid_mask, cv2.bitwise_not(protect))
    # second strict removal (stronger)
    mask2 = cv2.bitwise_and(grid_mask, cv2.bitwise_not(protect2))

    # inpaint (telea)
    nogrid = cv2.inpaint(img_bgr, (mask1>0).astype(np.uint8)*255, 3, cv2.INPAINT_TELEA)
    nogrid = cv2.inpaint(nogrid, (mask2>0).astype(np.uint8)*255, 3, cv2.INPAINT_TELEA)

    meta = {
        "ms": float(_now_ms() - t0),
        "mask1_pixels": int(np.sum(mask1>0)),
        "mask2_pixels": int(np.sum(mask2>0)),
        "km1": km1,
        "kh2": [int(max(15, W//70)), 1],
        "kv2": [1, int(max(15, H//70))],
    }
    return nogrid, grid_mask, mask2, meta


# =========================
# Grid kill B (LAB/GRAY best pick)
# =========================
def _gridkill_B(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, Any]]:
    # choose best binarization channel among GRAY, LAB, HSV
    t0 = _now_ms()
    best = None
    best_meta = None
    best_score = -1

    for mode in ["GRAY", "LAB", "HSV"]:
        bin_ink, meta = _binarize_ink(img_bgr, mode=mode if mode!="GRAY" else "AUTO")
        # score: ink not too low, not too high
        ink_ratio = meta.get("ink_ratio", 0.0)
        score = 1.0 - abs(ink_ratio - 0.18)  # target ~0.18
        if score > best_score:
            best_score = score
            best = bin_ink
            best_meta = meta

    # for B branch, output a "nogrid" as original (grid removal handled by A2/C)
    meta_out = {"ms": float(_now_ms()-t0), "best_channel": best_meta.get("channel", "NA")}
    return best, meta_out


# =========================
# Grid kill C (FFT notch - cheap)
# =========================
def _gridkill_C_fft(gray: np.ndarray, notches: int = 20, notch_r: int = 9) -> Tuple[np.ndarray, Dict[str, Any]]:
    t0 = _now_ms()
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    mag = np.log(np.abs(fshift) + 1.0)

    H, W = gray.shape[:2]
    cy, cx = H//2, W//2

    # find strongest peaks away from center
    mag2 = mag.copy()
    mag2[cy-20:cy+20, cx-20:cx+20] = 0
    flat_idx = np.argsort(mag2.ravel())[::-1]
    mask = np.ones((H, W), np.uint8)*255

    chosen = 0
    for idx in flat_idx[:5000]:
        y = idx // W
        x = idx % W
        dy = y - cy
        dx = x - cx
        if dy*dy + dx*dx < 40*40:
            continue
        # notch at (x,y) and symmetric
        cv2.circle(mask, (x,y), notch_r, 0, -1)
        cv2.circle(mask, (cx - dx, cy - dy), notch_r, 0, -1)
        chosen += 1
        if chosen >= notches:
            break

    # apply mask
    fshift2 = fshift * (mask/255.0)
    ishift = np.fft.ifftshift(fshift2)
    img_back = np.fft.ifft2(ishift)
    img_back = np.real(img_back)
    img_back = np.clip(img_back, 0, 255).astype(np.uint8)

    return img_back, {"ms": float(_now_ms()-t0), "notches": int(chosen), "notch_r": int(notch_r)}


# =========================
# OCR & scoring
# =========================
OPS = set(list("+-xX*/:"))
def _count_math_tokens(text: str) -> Tuple[int,int,int]:
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in OPS for ch in text)
    eq = text.count("=")
    return digits, ops, eq

def _ocr_tesseract(img_bin: np.ndarray) -> Dict[str, Any]:
    if pytesseract is None:
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}

    # tesseract expects black text on white background
    inv = cv2.bitwise_not(img_bin)

    cfg = "--oem 1 --psm 6 -c tessedit_char_whitelist=0123456789+-xX*/:()=., "
    data = pytesseract.image_to_data(inv, output_type=pytesseract.Output.DICT, config=cfg, lang="eng")

    confs = []
    words = []
    n = len(data.get("text", []))
    for i in range(n):
        w = data["text"][i].strip()
        c = data["conf"][i]
        try:
            c = float(c)
        except Exception:
            c = -1
        if w:
            words.append(w)
            if c >= 0:
                confs.append(c/100.0)

    text = " ".join(words)
    conf = float(np.mean(confs)) if confs else 0.0
    digits, ops, eq = _count_math_tokens(text)

    # math_score: prefer having digits+ops+eq, and conf
    score = 0.0
    score += _clamp(conf, 0.0, 1.0) * 0.5
    score += _clamp(digits/40.0, 0.0, 1.0) * 0.25
    score += _clamp(ops/20.0, 0.0, 1.0) * 0.15
    score += _clamp(eq/10.0, 0.0, 1.0) * 0.10

    return {"conf": conf, "text": text, "digits": digits, "ops": ops, "eq": eq, "score": float(score)}


def _simple_peaks_plot(proj: np.ndarray, width: int = 640, height: int = 180) -> np.ndarray:
    # draw a basic bar plot with cv2 (no matplotlib)
    proj = proj.astype(np.float32)
    if proj.size == 0:
        return np.zeros((height, width, 3), np.uint8)
    proj = proj - np.min(proj)
    if np.max(proj) > 1e-6:
        proj = proj / np.max(proj)

    canvas = np.zeros((height, width, 3), np.uint8)
    n = proj.size
    for x in range(width):
        i = int(x * n / width)
        v = float(proj[i])
        y = int((1.0 - v) * (height-1))
        cv2.line(canvas, (x, height-1), (x, y), (255,255,255), 1)
    return canvas


# =========================
# Main: process_image
# =========================
def process_image(
    image_path: str,
    out_dir: str,
    force_branch: str = "AUTO",
    debug: bool = True
) -> Dict[str, Any]:
    t0 = _now_ms()
    name = os.path.basename(image_path)
    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        return {"image_name": name, "error": "cannot_read_image", "decision": "RECAPTURE"}

    H0, W0 = img_bgr.shape[:2]
    rois, roi_meta = _find_rois(img_bgr, max_rois=3)

    debug_dir = os.path.join(out_dir, "debug_images")
    os.makedirs(debug_dir, exist_ok=True)

    # ROI overlay
    overlay = img_bgr.copy()
    for i,(x,y,w,h) in enumerate(rois, start=1):
        cv2.rectangle(overlay, (x,y), (x+w, y+h), (0,0,255), 2)
        cv2.putText(overlay, f"ROI{i}", (x+5, y+25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
    if debug:
        cv2.imwrite(os.path.join(debug_dir, f"{name}__roi_overlay.png"), overlay)

    best = None

    for roi_idx,(x,y,w,h) in enumerate(rois, start=1):
        roi_bgr = img_bgr[y:y+h, x:x+w].copy()

        ink_hint = _ink_hint_bgr(roi_bgr)

        # choose initial bin_ink for metrics
        bin_gray, _ = _binarize_ink(roi_bgr, mode="AUTO")

        gridm = _grid_metrics_v2(roi_bgr, bin_gray)
        grid_ratio = gridm["grid_ratio"]
        peaks_count = gridm["peaks_count"]
        ink_ratio = float(np.mean(bin_gray > 0))

        # Branch order
        branch_order = ["A2", "B", "C"]
        if force_branch != "AUTO":
            branch_order = [force_branch]
        else:
            if ink_hint["ink_is_purple_blue"]:
                branch_order = ["B", "A2", "C"]
            if gridm["is_dense"]:
                branch_order = ["A2", "C", "B"]

        # Peak debug plot
        proj_x = np.mean(bin_gray > 0, axis=0).astype(np.float32)
        proj_y = np.mean(bin_gray > 0, axis=1).astype(np.float32)
        px_img = _simple_peaks_plot(proj_x)
        py_img = _simple_peaks_plot(proj_y)
        peaks_plot = np.vstack([px_img, py_img])
        if debug:
            cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__peaks_plot.png"), peaks_plot)

        # Try branches, pick best math_score
        best_roi = None
        for br in branch_order:
            meta_branch = {}
            if br == "A2":
                bin_ink, _ = _binarize_ink(roi_bgr, mode="AUTO")
                nogrid, gridmask, gridmask2, meta_branch = _gridkill_A2(roi_bgr, bin_ink)
                # re-binarize after inpaint
                bin_clean, _ = _binarize_ink(nogrid, mode="AUTO")

                if debug:
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__A2__nogrid.png"), nogrid)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__A2__gridmask.png"), gridmask)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__A2__gridmask2.png"), gridmask2)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__A2__binink.png"), bin_ink)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__A2__binclean.png"), bin_clean)

            elif br == "B":
                bin_ink, meta_branch = _gridkill_B(roi_bgr)
                # mild clean
                bin_clean = cv2.medianBlur(bin_ink, 3)

                if debug:
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__B__binink.png"), bin_ink)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__B__binclean.png"), bin_clean)

            elif br == "C":
                gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
                fft_back, meta_branch = _gridkill_C_fft(gray, notches=22, notch_r=8)
                nogrid = cv2.cvtColor(fft_back, cv2.COLOR_GRAY2BGR)
                bin_ink, _ = _binarize_ink(nogrid, mode="AUTO")
                bin_clean = cv2.medianBlur(bin_ink, 3)

                if debug:
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__C__nogrid.png"), nogrid)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__C__binink.png"), bin_ink)
                    cv2.imwrite(os.path.join(debug_dir, f"{name}__roi{roi_idx}__AUTO__C__binclean.png"), bin_clean)

            else:
                continue

            # OCR both raw/clean; pick better score
            ocr_raw = _ocr_tesseract(bin_ink)
            ocr_clean = _ocr_tesseract(bin_clean)
            ocr_pick = "CLEAN" if ocr_clean["score"] >= ocr_raw["score"] else "RAW"
            ocr = ocr_clean if ocr_pick == "CLEAN" else ocr_raw

            item = {
                "image_name": name,
                "roi_index": roi_idx,
                "roi_xywh": [int(x), int(y), int(w), int(h)],
                "branch": br,
                "grid_ratio": float(grid_ratio),
                "grid_density": float(gridm["grid_density"]),
                "grid_line_energy": float(gridm["line_energy_ratio"]),
                "is_dense": bool(gridm["is_dense"]),
                "dense_score": float(gridm["dense_score"]),
                "ink_ratio": float(ink_ratio),
                "peaks_count": int(peaks_count),
                "ocr_pick": ocr_pick,
                "ocr_conf": float(ocr["conf"]),
                "digits": int(ocr["digits"]),
                "ops": int(ocr["ops"]),
                "eq": int(ocr["eq"]),
                "math_score": float(ocr["score"]),
                "text": ocr["text"],
                "meta": {
                    "grid_meta_v2": gridm,
                    "roi_meta": roi_meta,
                    "ink_hint": ink_hint,
                    "branch_order": branch_order,
                    "branch_info": meta_branch,
                    "ocr_raw": ocr_raw,
                    "ocr_clean": ocr_clean,
                },
                "paths": {
                    "roi_overlay": os.path.join(debug_dir, f"{name}__roi_overlay.png"),
                    "peaks_plot": os.path.join(debug_dir, f"{name}__roi{roi_idx}__peaks_plot.png"),
                },
            }

            # decision with PASS_HARD / PASS_SOFT
            if item["ocr_conf"] >= 0.22 and item["digits"] >= 8 and item["ops"] >= 3:
                item["decision"] = "PASS_HARD"
            elif item["ocr_conf"] >= 0.12 and item["digits"] >= 8 and item["ops"] >= 3:
                item["decision"] = "PASS_SOFT"
            else:
                item["decision"] = "OLY_DENSE_ROUTE_4V10" if item["is_dense"] else "RECAPTURE"

            # pick best per ROI by math_score then conf
            if (best_roi is None) or (item["math_score"], item["ocr_conf"]) > (best_roi["math_score"], best_roi["ocr_conf"]):
                best_roi = item

        # pick best among ROIs
        if best_roi is not None:
            if (best is None) or (best_roi["math_score"], best_roi["ocr_conf"]) > (best["math_score"], best["ocr_conf"]):
                best = best_roi

    if best is None:
        best = {"image_name": name, "decision": "RECAPTURE", "error": "no_result"}

    best["timing_ms"] = {"total_ms": float(_now_ms() - t0), "orig_hw": [int(H0), int(W0)]}
    return best

# engine_kmd_v8.py
# KMD_v8 — Grid Kill cấp 2: Branch D (Adaptive FFT Notch by Percentile + symmetry + DC-protect)
# deps: opencv-python, numpy, pytesseract

from __future__ import annotations
import os, json, math
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple, Optional

import cv2
import numpy as np

try:
    import pytesseract
except Exception:
    pytesseract = None


# =========================
# Utils I/O
# =========================
def write_json(path: str, obj: Dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def _safe_imwrite(path: str, img: np.ndarray) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cv2.imwrite(path, img)


def _to_gray(bgr: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)


def _norm01(x: np.ndarray) -> np.ndarray:
    x = x.astype(np.float32)
    mn, mx = float(x.min()), float(x.max())
    if mx - mn < 1e-6:
        return np.zeros_like(x, dtype=np.float32)
    return (x - mn) / (mx - mn)


# =========================
# ROI (ink blob) crop
# =========================
def _find_rois(bgr: np.ndarray, max_rois: int = 3) -> List[Tuple[int,int,int,int]]:
    """
    Tìm 1-3 ROI lớn dựa trên vùng "mực đậm" (ink blobs).
    """
    gray = _to_gray(bgr)
    # illumination normalize (cheap)
    blur = cv2.GaussianBlur(gray, (0,0), 25)
    norm = cv2.addWeighted(gray, 1.6, blur, -0.6, 0)

    thr = cv2.adaptiveThreshold(norm, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                cv2.THRESH_BINARY_INV, 35, 7)
    # nối cụm chữ
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (21, 9))
    blob = cv2.morphologyEx(thr, cv2.MORPH_CLOSE, k, iterations=2)

    cnts, _ = cv2.findContours(blob, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    H, W = gray.shape[:2]
    boxes = []
    for c in cnts:
        x,y,w,h = cv2.boundingRect(c)
        area = w*h
        if area < 0.02 * W * H:
            continue
        # expand a bit
        pad = int(0.02 * min(W,H))
        x0 = max(0, x-pad); y0 = max(0, y-pad)
        x1 = min(W, x+w+pad); y1 = min(H, y+h+pad)
        boxes.append((x0,y0,x1-x0,y1-y0, area))

    boxes.sort(key=lambda t: t[4], reverse=True)
    rois = [(x,y,w,h) for (x,y,w,h,_) in boxes[:max_rois]]
    if not rois:
        rois = [(0,0,W,H)]
    return rois


# =========================
# Grid metrics
# =========================
def _grid_ratio_raw(gray: np.ndarray) -> float:
    """
    Raw grid density proxy (0..~0.3 typically):
    dùng edge + hướng ngang/dọc.
    """
    g = cv2.GaussianBlur(gray, (3,3), 0)
    edges = cv2.Canny(g, 50, 150)

    # tách hướng bằng morphology line kernels
    k_h = cv2.getStructuringElement(cv2.MORPH_RECT, (31, 1))
    k_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 31))
    hor = cv2.morphologyEx(edges, cv2.MORPH_OPEN, k_h, iterations=1)
    ver = cv2.morphologyEx(edges, cv2.MORPH_OPEN, k_v, iterations=1)

    ratio = float((hor > 0).mean() * 0.5 + (ver > 0).mean() * 0.5)
    return ratio


def _periodicity_fft(gray: np.ndarray) -> float:
    """
    Grid periodicity score (0..1): grid -> peak clusters in spectrum.
    """
    g = gray.astype(np.float32)
    g = g - g.mean()
    F = np.fft.fftshift(np.fft.fft2(g))
    mag = np.log1p(np.abs(F))
    mag = _norm01(mag)
    H, W = mag.shape
    cy, cx = H//2, W//2

    # ignore DC neighborhood
    r = int(0.06 * min(H,W))
    mask = np.ones_like(mag, dtype=np.uint8)
    cv2.circle(mask, (cx,cy), r, 0, -1)

    # energy in top 0.2% after masking
    vals = mag[mask==1]
    p = np.percentile(vals, 99.8)
    score = float((vals > p).mean() * 500.0)  # scale to ~0..1
    return max(0.0, min(1.0, score))


# =========================
# Ink binarization
# =========================
def _bin_ink(gray: np.ndarray) -> np.ndarray:
    blur = cv2.GaussianBlur(gray, (3,3), 0)
    thr = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY_INV, 35, 9)
    return thr


# =========================
# Branch A2: geometric line kill
# =========================
def _grid_kill_A2(gray: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    edges = cv2.Canny(cv2.GaussianBlur(gray, (3,3), 0), 50, 150)
    k_h = cv2.getStructuringElement(cv2.MORPH_RECT, (41, 1))
    k_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 41))
    hor = cv2.morphologyEx(edges, cv2.MORPH_OPEN, k_h, iterations=1)
    ver = cv2.morphologyEx(edges, cv2.MORPH_OPEN, k_v, iterations=1)
    gridmask = cv2.bitwise_or(hor, ver)
    gridmask = cv2.dilate(gridmask, cv2.getStructuringElement(cv2.MORPH_RECT,(3,3)), iterations=1)

    # inpaint to remove grid
    nogrid = cv2.inpaint(gray, (gridmask>0).astype(np.uint8), 3, cv2.INPAINT_TELEA)
    meta = {"a2_grid_pixels": int((gridmask>0).sum())}
    return nogrid, gridmask, meta


# =========================
# Branch B: LAB ink separation (purple/blue)
# =========================
def _grid_kill_B(bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
    L, A, Bc = cv2.split(lab)

    # Ink (purple/blue) tends to pop in A channel; grid (blue) also, so we use combo:
    x = cv2.addWeighted(A, 1.2, Bc, -0.2, 0)
    x = cv2.GaussianBlur(x, (3,3), 0)

    thr = cv2.adaptiveThreshold(x, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                cv2.THRESH_BINARY_INV, 35, 5)

    # build pseudo-gray where ink kept stronger
    out = cv2.bitwise_and(_to_gray(bgr), _to_gray(bgr), mask=cv2.bitwise_not(thr))
    meta = {"b_mode": "LAB(A*1.2 + B*-0.2) + adaptive"}
    return out, thr, meta


# =========================
# Branch C: fixed FFT notch (old style)
# =========================
def _grid_kill_C(gray: np.ndarray, notch_r: int = 8, notches: int = 16) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    g = gray.astype(np.float32)
    g = g - g.mean()
    F = np.fft.fftshift(np.fft.fft2(g))
    mag = np.abs(F)
    H, W = mag.shape
    cy, cx = H//2, W//2

    # take strongest peaks excluding DC
    rr = int(0.06*min(H,W))
    mag2 = mag.copy()
    mag2[cy-rr:cy+rr, cx-rr:cx+rr] = 0

    # pick top-k points
    idx = np.argpartition(mag2.ravel(), -notches)[-notches:]
    pts = [np.unravel_index(i, mag2.shape) for i in idx]

    mask = np.ones((H,W), np.float32)
    for (y,x) in pts:
        cv2.circle(mask, (x,y), notch_r, 0.0, -1)
        # symmetric
        ys, xs = (2*cy - y), (2*cx - x)
        if 0 <= ys < H and 0 <= xs < W:
            cv2.circle(mask, (xs,ys), notch_r, 0.0, -1)

    # keep DC
    cv2.circle(mask, (cx,cy), rr, 1.0, -1)

    F2 = F * mask
    rec = np.fft.ifft2(np.fft.ifftshift(F2))
    out = np.clip(np.real(rec) + gray.mean(), 0, 255).astype(np.uint8)

    gridmask = (mask < 0.5).astype(np.uint8) * 255
    meta = {"c_notches": int(notches), "c_notch_r": int(notch_r)}
    return out, gridmask, meta


# =========================
# Branch D: Adaptive FFT notch by Percentile 99.8 (thầy đề xuất) + symmetry + DC protect
# =========================
def _grid_kill_D(gray: np.ndarray, p: float = 99.8, notch_r: int = 7, max_peaks: int = 40) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    g = gray.astype(np.float32)
    g = g - g.mean()

    F = np.fft.fftshift(np.fft.fft2(g))
    mag = np.log1p(np.abs(F))
    H, W = mag.shape
    cy, cx = H//2, W//2

    # ignore DC neighborhood
    rr = int(0.06*min(H,W))
    work = mag.copy()
    work[cy-rr:cy+rr, cx-rr:cx+rr] = 0

    # percentile threshold on remaining spectrum
    vals = work.ravel()
    thr = np.percentile(vals, p)

    # candidate peaks
    cand = np.zeros_like(work, dtype=np.uint8)
    cand[work >= thr] = 255

    # thin + take local maxima-ish by dilation
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3))
    dil = cv2.dilate(work, k, iterations=1)
    locmax = (work >= dil - 1e-6)
    cand = (cand > 0) & locmax

    ys, xs = np.where(cand)
    # sort peaks by magnitude desc
    order = np.argsort(work[ys, xs])[::-1]
    ys, xs = ys[order], xs[order]

    mask = np.ones((H,W), np.float32)
    kept = 0
    for y, x in zip(ys, xs):
        if kept >= max_peaks:
            break
        # skip very near DC
        if abs(y-cy) < rr and abs(x-cx) < rr:
            continue

        cv2.circle(mask, (int(x), int(y)), notch_r, 0.0, -1)
        # symmetric peak
        ys2, xs2 = (2*cy - int(y)), (2*cx - int(x))
        if 0 <= ys2 < H and 0 <= xs2 < W:
            cv2.circle(mask, (int(xs2), int(ys2)), notch_r, 0.0, -1)
        kept += 1

    # protect DC / low-freq
    cv2.circle(mask, (cx,cy), rr, 1.0, -1)

    F2 = F * mask
    rec = np.fft.ifft2(np.fft.ifftshift(F2))
    out = np.clip(np.real(rec) + gray.mean(), 0, 255).astype(np.uint8)

    gridmask = (mask < 0.5).astype(np.uint8) * 255
    meta = {"d_percentile": float(p), "d_notch_r": int(notch_r), "d_peaks": int(kept), "d_thr": float(thr)}
    return out, gridmask, meta


# =========================
# OCR
# =========================
def _ocr(gray: np.ndarray) -> Tuple[str, float]:
    if pytesseract is None:
        return "", 0.0
    cfg = "--psm 6 -c tessedit_char_whitelist=0123456789+-=()xX/:.,"
    data = pytesseract.image_to_data(gray, config=cfg, output_type=pytesseract.Output.DICT)
    txt = " ".join([t for t in data.get("text", []) if t.strip()])
    confs = []
    for c in data.get("conf", []):
        try:
            v = float(c)
            if v >= 0:
                confs.append(v)
        except Exception:
            pass
    conf = float(np.mean(confs)/100.0) if confs else 0.0
    return txt, conf


def _count_math_tokens(text: str) -> Tuple[int,int,int]:
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-*/:xX" for ch in text)
    eq = text.count("=")
    return digits, ops, eq


def _math_score(ocr_conf: float, digits: int, ops: int, eq: int) -> float:
    return float(ocr_conf*1.2 + min(1.0, digits/20.0) * 0.6 + min(1.0, ops/6.0) * 0.4 + min(1.0, eq/3.0)*0.3)


# =========================
# Main process per image
# =========================
@dataclass
class Calib:
    grid_p25: float = 0.12
    grid_p90: float = 0.26

    def norm(self, raw: float) -> float:
        if self.grid_p90 <= self.grid_p25 + 1e-6:
            return 0.0
        x = (raw - self.grid_p25) / (self.grid_p90 - self.grid_p25)
        return float(max(0.0, min(1.0, x)))


def process_image(
    img_path: str,
    out_dir: str,
    calib: Calib,
    debug: bool = True
) -> Dict[str, Any]:

    bgr = cv2.imread(img_path, cv2.IMREAD_COLOR)
    if bgr is None:
        return {"error": "cannot_read", "path": img_path}

    base = os.path.basename(img_path)
    dbg_dir = os.path.join(out_dir, "debug_images")
    os.makedirs(dbg_dir, exist_ok=True)

    rois = _find_rois(bgr, max_rois=3)

    # ROI overlay
    if debug:
        ov = bgr.copy()
        for i,(x,y,w,h) in enumerate(rois, start=1):
            cv2.rectangle(ov, (x,y), (x+w, y+h), (0,0,255), 3)
            cv2.putText(ov, f"ROI{i}", (x+6,y+28), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0,0,255), 2)
        _safe_imwrite(os.path.join(dbg_dir, f"{base}__roi_overlay.png"), ov)

    best = None

    for ri,(x,y,w,h) in enumerate(rois, start=1):
        roi_bgr = bgr[y:y+h, x:x+w].copy()
        roi_gray = _to_gray(roi_bgr)

        grid_raw = _grid_ratio_raw(roi_gray)
        per = _periodicity_fft(roi_gray)
        grid_norm = calib.norm(grid_raw)

        # Auto-branch policy v8:
        # - periodicity cao => ưu tiên D (adaptive FFT), rồi C
        # - grid_norm cao nhưng per thấp => ưu tiên A2
        # - nghi mực màu (roi BGR) => thử B
        candidates = []

        # quick ink-color heuristic: if blue channel dominates -> likely blue/purple ink
        b_mean = float(np.mean(roi_bgr[:,:,0]))
        r_mean = float(np.mean(roi_bgr[:,:,2]))
        ink_color = 1.0 if (b_mean > r_mean + 8.0) else 0.0

        if per >= 0.45:
            candidates.append("D")
            candidates.append("C")
        if grid_norm >= 0.55:
            candidates.append("A2")
        if ink_color >= 0.5:
            candidates.append("B")

        # ensure all branches attempted at most once, keep order
        seen = set()
        order = []
        for c in candidates + ["A2","B","C","D"]:
            if c not in seen:
                order.append(c)
                seen.add(c)

        for br in order[:4]:  # cap tries
            if br == "A2":
                clean, gridmask, meta = _grid_kill_A2(roi_gray)
            elif br == "B":
                clean, gridmask, meta = _grid_kill_B(roi_bgr)
                clean = cv2.GaussianBlur(clean, (3,3), 0)
            elif br == "C":
                clean, gridmask, meta = _grid_kill_C(roi_gray)
            else:  # "D"
                clean, gridmask, meta = _grid_kill_D(roi_gray)

            binink = _bin_ink(clean)
            # convert for OCR: black text on white
            ocr_img = cv2.bitwise_not(binink)

            txt, conf = _ocr(ocr_img)
            digits, ops, eq = _count_math_tokens(txt)
            score = _math_score(conf, digits, ops, eq)

            item = {
                "image": base,
                "roi": [int(x),int(y),int(w),int(h)],
                "roi_id": ri,
                "branch": br,
                "grid_ratio_raw": float(grid_raw),
                "grid_ratio_norm": float(grid_norm),
                "grid_periodicity": float(per),
                "ink_color": float(ink_color),
                "ocr_conf": float(conf),
                "digits": int(digits),
                "ops": int(ops),
                "eq": int(eq),
                "math_score": float(score),
                "ocr_text": txt[:200],
                "meta": meta,
            }

            # Debug dumps
            if debug:
                tag = f"{base}__roi{ri}__AUTO__{br}"
                _safe_imwrite(os.path.join(dbg_dir, f"{tag}__gridmask.png"), gridmask)
                _safe_imwrite(os.path.join(dbg_dir, f"{tag}__binclean.png"), binink)

            if (best is None) or (item["math_score"] > best["math_score"]):
                best = item

    # decision thresholds
    dense = (best["grid_ratio_norm"] >= 0.75) or (best["grid_periodicity"] >= 0.75)
    if dense:
        decision = "OLY_DENSE_ROUTE_4V10"
    else:
        if best["ocr_conf"] >= 0.25 and best["digits"] >= 10 and best["ops"] >= 3:
            decision = "PASS_HARD"
        elif best["ocr_conf"] >= 0.15 and best["digits"] >= 8 and best["ops"] >= 2:
            decision = "PASS_SOFT"
        else:
            decision = "RECAPTURE"

    best["decision"] = decision
    return best

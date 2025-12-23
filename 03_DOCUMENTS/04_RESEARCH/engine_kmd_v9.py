# engine_kmd_v9.py — KMD v9
# Branch D = DSP FFT Notch (Gemini Ghost Cleaner style) on Green channel
# No matplotlib dependency.

from __future__ import annotations
import os, json, time, math, re
from typing import Dict, Any, Tuple, List, Optional

import numpy as np
import cv2

try:
    import pytesseract
except Exception:
    pytesseract = None

MATH_WHITELIST = "0123456789+-=xX/() "

PASS_HARD_CONF = 0.20
PASS_SOFT_CONF = 0.12   # thực dụng hơn (Gemini thắng nhờ ngưỡng mềm)
PASS_SOFT_DIGITS = 5    # Gemini WINNER ~ digits>=5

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
        raise RuntimeError(f"Encode fail: {path}")
    buf.tofile(path)

def _clahe_u8(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    return clahe.apply(gray)

def _adaptive_bin_inv(gray_u8: np.ndarray, block: int = 31, C: int = 15) -> np.ndarray:
    g = cv2.GaussianBlur(gray_u8, (3,3), 0)
    return cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                 cv2.THRESH_BINARY_INV, block, C)

def _dilate_minus(bin_inv: np.ndarray) -> np.ndarray:
    kernel_h = np.ones((1, 3), np.uint8)
    return cv2.dilate(bin_inv, kernel_h, iterations=1)

def _ocr_data_conf_and_text(bin_inv: np.ndarray) -> Tuple[float, str]:
    if pytesseract is None:
        return 0.0, ""
    # Tesseract expects black text on white background:
    img = 255 - bin_inv
    config = f'--oem 3 --psm 6 -c tessedit_char_whitelist="{MATH_WHITELIST}"'
    # text
    text = pytesseract.image_to_string(img, config=config).strip()
    # conf from data
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=config, lang="eng")
    confs = []
    for c in data.get("conf", []):
        try:
            v = float(c)
            if v >= 0:
                confs.append(v/100.0)
        except Exception:
            pass
    conf = float(np.mean(confs)) if confs else 0.0
    return conf, text

def _digits_ops(text: str) -> Tuple[int,int]:
    digits = len(re.findall(r"\d", text))
    ops = len(re.findall(r"[+\-=xX/]", text))
    return digits, ops

def _grid_ratio_raw(gray_u8: np.ndarray) -> float:
    """
    Grid-raw = line energy ratio via morphology (ổn định hơn Hough).
    """
    b = _adaptive_bin_inv(_clahe_u8(gray_u8), 31, 15)  # ink+grid are white
    h, w = b.shape[:2]
    kx = max(15, w // 60)
    ky = max(15, h // 60)
    horiz = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1)), iterations=1)
    vert  = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky)), iterations=1)
    lines = cv2.bitwise_or(horiz, vert)
    return float(np.count_nonzero(lines) / lines.size)

def _fft_notch_green(img_bgr: np.ndarray, percentile: float = 99.95, notch_r: int = 2) -> Tuple[np.ndarray, Dict[str,Any]]:
    """
    Branch D — FFT notch on Green channel like Gemini V5.
    """
    b, g, r = cv2.split(img_bgr)

    dft_shift = np.fft.fftshift(np.fft.fft2(g))
    rows, cols = g.shape
    crow, ccol = rows // 2, cols // 2

    mag_spec = 20.0 * np.log(np.abs(dft_shift) + 1.0)

    temp = mag_spec.copy()
    temp[crow-40:crow+40, ccol-40:ccol+40] = 0  # remove low-freq center

    thr = float(np.percentile(temp, percentile))
    peaks = np.where(temp > thr)

    mask = np.ones((rows, cols), np.uint8)
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (int(x), int(y)), int(notch_r), 0, -1)

    f_ishift = np.fft.ifftshift(dft_shift * mask)
    img_back = np.abs(np.fft.ifft2(f_ishift))

    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    res = _clahe_u8(res)

    return res, {
        "percentile": percentile,
        "notch_r": notch_r,
        "peaks_count": int(len(peaks[0])),
        "thr": thr,
    }

def _branch_D_pipeline(img_bgr: np.ndarray, dbg_dir: str, tag: str) -> Tuple[np.ndarray, np.ndarray, Dict[str,Any]]:
    """
    Returns:
      gray_res_u8, bin_inv, meta
    """
    best = None
    # Multi-try (đúng tinh thần “DSP percentile” của thầy)
    for p in (99.80, 99.90, 99.95):
        for r in (2, 3):
            gray_res, meta = _fft_notch_green(img_bgr, percentile=p, notch_r=r)
            bin_inv = _adaptive_bin_inv(gray_res, 31, 15)
            bin_inv = _dilate_minus(bin_inv)
            conf, text = _ocr_data_conf_and_text(bin_inv)
            digits, ops = _digits_ops(text)

            score = (min(1.0, conf) * 0.6) + (min(1.0, digits/12.0) * 0.3) + (min(1.0, ops/6.0) * 0.1)
            cand = (score, conf, digits, ops, p, r, gray_res, bin_inv, meta, text)

            if best is None or cand[0] > best[0]:
                best = cand

    assert best is not None
    score, conf, digits, ops, p, r, gray_res, bin_inv, meta, text = best

    # debug dump
    _save_image(os.path.join(dbg_dir, f"{tag}__D__gray.png"), gray_res)
    _save_image(os.path.join(dbg_dir, f"{tag}__D__bininv.png"), bin_inv)

    meta2 = dict(meta)
    meta2.update({"best_score": float(score), "best_conf": float(conf), "best_digits": int(digits), "best_ops": int(ops)})

    return gray_res, bin_inv, {"fft": meta2, "text": text, "conf": float(conf), "digits": int(digits), "ops": int(ops)}

def _decision(grid_raw: float, conf: float, digits: int, ops: int) -> str:
    # HARD: đủ tự chấm
    if conf >= PASS_HARD_CONF and digits >= 8 and ops >= 3:
        return "PASS_HARD"
    # SOFT: đủ “có hy vọng” (như thực nghiệm của thầy)
    if conf >= PASS_SOFT_CONF and digits >= PASS_SOFT_DIGITS:
        return "PASS_SOFT"
    # Dense-route chỉ khi grid thật sự cao (đừng bão hòa như V8)
    if grid_raw >= 0.20:
        return "OLY_DENSE_ROUTE_4V10"
    return "RECAPTURE"

def process_image(img_path: str, out_dir: str) -> Dict[str,Any]:
    _ensure_dir(out_dir)
    dbg_dir = os.path.join(out_dir, "debug_images")
    _ensure_dir(dbg_dir)

    img = _read_bgr(img_path)
    base = os.path.basename(img_path)
    tag = base

    # Save orig
    _save_image(os.path.join(dbg_dir, f"{tag}__orig.jpg"), img)

    # Grid raw BEFORE killing (stable)
    gray0 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    grid_raw = _grid_ratio_raw(gray0)

    # Branch D first (Gemini-style)
    gray_res, bin_inv, metaD = _branch_D_pipeline(img, dbg_dir, tag)

    conf = float(metaD["conf"])
    text = str(metaD["text"])
    digits = int(metaD["digits"])
    ops = int(metaD["ops"])

    decision = _decision(grid_raw, conf, digits, ops)

    return {
        "image_name": base,
        "branch": "D",
        "grid_ratio_raw": float(grid_raw),
        "ocr_conf": conf,
        "digits": digits,
        "ops": ops,
        "decision": decision,
        "text": text[:4000],
        "meta": metaD["fft"],
        "paths": {
            "orig": os.path.join(dbg_dir, f"{tag}__orig.jpg"),
            "D_gray": os.path.join(dbg_dir, f"{tag}__D__gray.png"),
            "D_bininv": os.path.join(dbg_dir, f"{tag}__D__bininv.png"),
        }
    }

def write_json(path: str, obj: Any) -> None:
    _ensure_dir(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

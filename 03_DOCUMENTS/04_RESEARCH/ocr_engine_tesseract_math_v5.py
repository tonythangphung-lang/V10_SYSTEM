# ocr_engine_tesseract_math_v5.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Dict, Any, Tuple, List

import cv2
import numpy as np
import pytesseract


@dataclass
class OcrResult:
    text: str
    confidence: float
    symbols_ok: bool
    engine: str
    meta: Dict[str, Any]


def _safe_mkdir(path: str) -> None:
    import os
    os.makedirs(path, exist_ok=True)


def _ink_bbox(bin_img_black_text: np.ndarray) -> Optional[Tuple[int, int, int, int]]:
    """
    bin_img_black_text: white background (255), black text (0)
    return (x1,y1,x2,y2) bbox of ink area; None if too little ink
    """
    ink = (bin_img_black_text == 0).astype(np.uint8)
    if ink.sum() < 500:  # too little
        return None

    ys = ink.sum(axis=1)
    xs = ink.sum(axis=0)

    h, w = ink.shape
    y_idx = np.where(ys > max(10, int(0.002 * w)))[0]
    x_idx = np.where(xs > max(10, int(0.002 * h)))[0]
    if len(y_idx) == 0 or len(x_idx) == 0:
        return None

    y1, y2 = int(y_idx[0]), int(y_idx[-1])
    x1, x2 = int(x_idx[0]), int(x_idx[-1])

    pad = 12
    x1 = max(0, x1 - pad); y1 = max(0, y1 - pad)
    x2 = min(w - 1, x2 + pad); y2 = min(h - 1, y2 + pad)
    return (x1, y1, x2, y2)


def _remove_grid_lines(bin_img_black_text: np.ndarray) -> np.ndarray:
    """
    Remove long horizontal/vertical lines (grid paper).
    Input: white bg 255, black text 0
    """
    img = bin_img_black_text.copy()

    # Invert for morphology (lines become white)
    inv = 255 - img

    # detect horizontal long lines
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (45, 1))
    h_lines = cv2.morphologyEx(inv, cv2.MORPH_OPEN, h_kernel, iterations=1)

    # detect vertical long lines
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 45))
    v_lines = cv2.morphologyEx(inv, cv2.MORPH_OPEN, v_kernel, iterations=1)

    grid = cv2.bitwise_or(h_lines, v_lines)

    # subtract grid from inv, then invert back
    inv_clean = cv2.bitwise_and(inv, cv2.bitwise_not(grid))
    clean = 255 - inv_clean

    return clean


def _normalize_illumination(gray: np.ndarray) -> np.ndarray:
    # remove shadow by dividing by blurred background
    bg = cv2.medianBlur(gray, 31)
    norm = cv2.divide(gray, bg, scale=255)
    return norm


def _tess_conf_and_text(img_gray_or_bin: np.ndarray, psm: int) -> Tuple[float, str]:
    # KHÔNG dùng dấu nháy kép trong config để tránh lỗi shlex trên Windows
    whitelist = "0123456789+-=()xX:/., "
    cfg = (
        f"--oem 1 --psm {psm} "
        f"-c tessedit_char_whitelist={whitelist}"
    )

    data = pytesseract.image_to_data(
        img_gray_or_bin,
        output_type=pytesseract.Output.DICT,
        config=cfg
    )

    texts: List[str] = []
    confs: List[int] = []

    n = len(data.get("text", []))
    for i in range(n):
        t = (data["text"][i] or "").strip()
        try:
            c = int(float(data["conf"][i]))
        except Exception:
            c = -1
        if t:
            texts.append(t)
        if c >= 0:
            confs.append(c)

    text = " ".join(texts).strip()
    conf = float(np.mean(confs)) / 100.0 if confs else 0.0
    return conf, text

def run_ocr(image_path: str, debug_dir: Optional[str] = None) -> Dict[str, Any]:
    engine = "tesseract_math_v5"

    img = cv2.imread(image_path)
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "engine": engine, "meta": {"error": "IMREAD_FAILED"}}

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 1) normalize illumination (khử bóng)
    norm = _normalize_illumination(gray)

    # 2) nhẹ tay denoise
    norm = cv2.GaussianBlur(norm, (3, 3), 0)

    # 3) binarize (Otsu) -> ensure black text on white
    _, th = cv2.threshold(norm, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # nếu nền bị đảo (nhiều đen) thì đảo lại
    if np.mean(th) < 127:
        th = 255 - th

    # 4) remove grid lines
    clean = _remove_grid_lines(th)

    # 5) crop ink area (bỏ vùng đen lớn)
    bbox = _ink_bbox(clean)
    if bbox is not None:
        x1, y1, x2, y2 = bbox
        clean_crop = clean[y1:y2+1, x1:x2+1]
    else:
        clean_crop = clean

    # 6) Upscale nhẹ để OCR dễ đọc
    clean_crop = cv2.resize(clean_crop, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

    # 7) chạy 2 PSM, chọn cái tốt hơn
    conf6, text6 = _tess_conf_and_text(clean_crop, psm=6)   # block
    conf11, text11 = _tess_conf_and_text(clean_crop, psm=11) # sparse text

    if conf11 > conf6:
        confidence, text, psm_used = conf11, text11, 11
    else:
        confidence, text, psm_used = conf6, text6, 6

    # symbols_ok: có số + có toán tử cơ bản
    has_digit = any(ch.isdigit() for ch in text)
    has_op = any(op in text for op in ["+", "-", "=", "(", ")", "x", "X"])
    symbols_ok = bool(has_digit and has_op)

    meta = {
        "psm_used": psm_used,
        "bbox": bbox,
        "mean_gray": float(np.mean(gray)),
        "mean_bin": float(np.mean(clean_crop)),
    }

    if debug_dir:
        _safe_mkdir(debug_dir)
        base = image_path.split("\\")[-1].split("/")[-1].replace(".jpg", "").replace(".png", "")
        cv2.imwrite(f"{debug_dir}/v5_norm_{base}.png", norm)
        cv2.imwrite(f"{debug_dir}/v5_th_{base}.png", th)
        cv2.imwrite(f"{debug_dir}/v5_clean_{base}.png", clean)
        cv2.imwrite(f"{debug_dir}/v5_crop_{base}.png", clean_crop)

    return {"text": text, "confidence": float(confidence), "symbols_ok": bool(symbols_ok), "engine": engine, "meta": meta}

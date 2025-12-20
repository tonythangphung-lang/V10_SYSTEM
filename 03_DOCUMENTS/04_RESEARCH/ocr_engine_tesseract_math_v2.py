from __future__ import annotations
from typing import Dict, Any, Tuple, List
import re
import cv2
import numpy as np
import pytesseract

# Nếu cần set path tesseract (thường không cần vì thầy đã chạy tesseract --version OK)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

_ALLOWED = set("0123456789+-=() \n\r\t")

def _symbols_ok(text: str) -> bool:
    if not text:
        return False
    bad = sum(1 for ch in text if ch not in _ALLOWED)
    return (bad / max(1, len(text))) < 0.15

def _remove_grid_from_binary(bin_img: np.ndarray) -> np.ndarray:
    """
    bin_img: uint8, nền trắng 255, chữ đen 0
    Mục tiêu: tách mask đường kẻ dài ngang/dọc rồi xóa khỏi ảnh
    """
    inv = 255 - bin_img  # chữ+line = trắng

    h, w = inv.shape[:2]
    hk = max(30, w // 18)   # dài hơn v1
    vk = max(30, h // 18)

    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1))
    vertical_kernel   = cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk))

    hor = cv2.morphologyEx(inv, cv2.MORPH_OPEN, horizontal_kernel, iterations=1)
    ver = cv2.morphologyEx(inv, cv2.MORPH_OPEN, vertical_kernel, iterations=1)

    lines_mask = cv2.bitwise_or(hor, ver)

    # Xóa đường kẻ: set pixel đường kẻ về nền trắng (255) trên bin_img
    cleaned = bin_img.copy()
    cleaned[lines_mask > 0] = 255
    return cleaned

def _preprocess(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, Any]]:
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    # 1) Crop bỏ phần đen / mép dưới (rất hay gây nhiễu)
    h0, w0 = gray.shape[:2]
    top = int(h0 * 0.03)
    bottom = int(h0 * 0.10)   # bỏ 10% đáy
    left = int(w0 * 0.03)
    right = int(w0 * 0.03)
    gray = gray[top:h0-bottom, left:w0-right]

    # 2) upscale 2x
    gray = cv2.resize(gray, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)

    # 3) “Tách nền” bằng MORPH_OPEN (đánh thẳng vào lưới ô ly nhạt)
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 35))
    bg = cv2.morphologyEx(gray, cv2.MORPH_OPEN, k)
    diff = cv2.subtract(bg, gray)  # chữ đậm -> sáng, lưới nhạt -> yếu hơn

    diff = cv2.normalize(diff, None, 0, 255, cv2.NORM_MINMAX)

    # 4) Threshold Otsu
    _, bin_img = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # 5) Xóa grid bằng morphology dài
    cleaned = _remove_grid_from_binary(bin_img)

    # 6) Đậm chữ nhẹ (closing)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_CLOSE, kernel, iterations=1)

    dbg = {
        "preprocess": "crop+open_bg_subtract+otsu+remove_grid+close",
        "shape": cleaned.shape,
    }
    return cleaned, dbg

def run_ocr(image_path: str, save_debug_path: str | None = None) -> Dict[str, Any]:
    img = cv2.imread(image_path)
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "lines": [], "debug": {"error": "IMG_READ_FAIL"}}

    proc, dbg = _preprocess(img)

    if save_debug_path:
        cv2.imwrite(save_debug_path, proc)

    # Tesseract config cho “math-digits”
    # PSM 6: block text; nếu cần sẽ thử PSM 11 ở script debug
    config = (
        "--oem 1 "
        "--psm 6 "
        "-c preserve_interword_spaces=1 "
        "-c tessedit_char_whitelist=0123456789+-=()"
    )

    text = pytesseract.image_to_string(proc, lang="eng", config=config)

    # confidence: trung bình token
    data = pytesseract.image_to_data(proc, lang="eng", config=config, output_type=pytesseract.Output.DICT)
    confs = []
    for c in data.get("conf", []):
        try:
            v = float(c)
            if v >= 0:
                confs.append(v)
        except Exception:
            pass
    confidence = (sum(confs) / len(confs) / 100.0) if confs else 0.0

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]

    return {
        "text": text,
        "confidence": confidence,
        "symbols_ok": _symbols_ok(text),
        "lines": lines,
        "debug": {**dbg, "config": config, "lines_len": len(lines)},
    }

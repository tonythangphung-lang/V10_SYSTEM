# ocr_engine_tesseract_math_v3.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, List, Tuple
import os
import shutil

import cv2
import numpy as np
import pytesseract


# ========= CONFIG =========
# Nếu PATH đã OK thì không cần set. Nếu vẫn lỗi, mở comment và chỉnh đường dẫn:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


MATH_WHITELIST = "0123456789()[]{}+-=xX.,:/ "  # thêm ký tự cần thiết nếu muốn
TESS_CONFIG = (
    "--oem 3 --psm 6 "
    f"-c tessedit_char_whitelist={MATH_WHITELIST}"
)

# psm 6: assume a block of text lines (hợp với bài làm nhiều dòng)


def _find_tesseract_cmd() -> str | None:
    # ưu tiên PATH
    cmd = shutil.which("tesseract")
    if cmd:
        return cmd

    # fallback phổ biến trên Windows
    candidates = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None


def _deskew_banding(gray: np.ndarray) -> np.ndarray:
    """
    Khử sọc ngang (banding) rẻ:
    - lấy median theo từng hàng (row median)
    - làm mượt profile
    - trừ offset theo hàng để cân sáng
    """
    g = gray.astype(np.float32)
    row_med = np.median(g, axis=1).astype(np.float32)          # (H,)
    row_med_s = cv2.GaussianBlur(row_med.reshape(-1, 1), (1, 51), 0).reshape(-1)
    baseline = float(np.median(row_med_s))
    corr = g - (row_med_s[:, None] - baseline)
    corr = np.clip(corr, 0, 255).astype(np.uint8)
    return corr


def _preprocess_for_math(img_bgr: np.ndarray, scale: float = 2.0) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Preprocess nhẹ nhưng “đúng thuốc” cho giấy ô ly + sọc scan:
    1) scale up
    2) khử banding
    3) CLAHE tăng tương phản
    4) adaptive threshold (Binary INV) => chữ trắng nền đen
    5) đảo lại => chữ đen nền trắng cho Tesseract
    """
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    if scale != 1.0:
        gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)

    corr = _deskew_banding(gray)

    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    g = clahe.apply(corr)
    g = cv2.GaussianBlur(g, (3, 3), 0)

    # chữ+grid => màu trắng, nền => đen
    bw = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        31, 9
    )

    # dọn noise nhẹ (đừng mạnh tay kẻo bay chữ)
    bw = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)), iterations=1)

    # Tesseract thích chữ đen nền trắng
    out = 255 - bw

    meta = {
        "scale": scale,
        "shape": out.shape,
    }
    return out, meta


def _symbols_ok(text: str) -> bool:
    if not text:
        return False
    # có ít nhất vài chữ số và có toán tử cơ bản
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-=" for ch in text)
    # nếu toàn ==== thì ops nhiều nhưng digits ít
    return (digits >= 5) and (ops >= 1)


def run_ocr(image_path: str, debug_dir: str | None = None) -> Dict[str, Any]:
    # đảm bảo tesseract_cmd
    cmd = _find_tesseract_cmd()
    if cmd:
        pytesseract.pytesseract.tesseract_cmd = cmd

    img = cv2.imread(image_path)
    if img is None:
        return {
            "engine": "tesseract_math_v3",
            "text": "",
            "lines": [],
            "confidence": 0.0,
            "symbols_ok": False,
            "error": f"Cannot read image: {image_path}",
        }

    proc, meta = _preprocess_for_math(img, scale=2.0)

    if debug_dir:
        os.makedirs(debug_dir, exist_ok=True)
        base = os.path.splitext(os.path.basename(image_path))[0]
        cv2.imwrite(os.path.join(debug_dir, f"dbg_proc_{base}.png"), proc)

    # OCR text
    text = pytesseract.image_to_string(proc, lang="eng", config=TESS_CONFIG)
    text = text.replace("\r\n", "\n").strip()

    # OCR confidences bằng image_to_data
    data = pytesseract.image_to_data(proc, lang="eng", config=TESS_CONFIG, output_type=pytesseract.Output.DICT)
    confs = []
    for c in data.get("conf", []):
        try:
            v = float(c)
            if v >= 0:
                confs.append(v)
        except Exception:
            pass
    conf = float(np.mean(confs) / 100.0) if confs else 0.0  # đưa về 0..1

    lines = [ln.strip() for ln in text.split("\n") if ln.strip()]

    return {
        "engine": "tesseract_math_v3",
        "text": text,
        "lines": lines,              # QUAN TRỌNG: auto_ok_gate cần lines
        "confidence": conf,          # 0..1
        "symbols_ok": _symbols_ok(text),
        "meta": meta,
        "error": None,
    }

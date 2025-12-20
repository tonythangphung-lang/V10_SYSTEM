# ocr_engine_tesseract_math_v4.py
from __future__ import annotations

from typing import Dict, Any, Tuple
import os
import shutil

import cv2
import numpy as np
import pytesseract


# Nếu PATH đã OK thì không cần set. Nếu vẫn lỗi, mở comment và chỉnh:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


MATH_WHITELIST = "0123456789()[]{}+-=xX.,:/ "
TESS_CONFIG = (
    "--oem 3 --psm 6 "
    "-c preserve_interword_spaces=1 "
    f"-c tessedit_char_whitelist={MATH_WHITELIST}"
)

def _find_tesseract_cmd() -> str | None:
    cmd = shutil.which("tesseract")
    if cmd:
        return cmd
    candidates = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None


def _deskew_banding(gray: np.ndarray) -> np.ndarray:
    g = gray.astype(np.float32)
    row_med = np.median(g, axis=1).astype(np.float32)
    row_med_s = cv2.GaussianBlur(row_med.reshape(-1, 1), (1, 51), 0).reshape(-1)
    baseline = float(np.median(row_med_s))
    corr = g - (row_med_s[:, None] - baseline)
    corr = np.clip(corr, 0, 255).astype(np.uint8)
    return corr


def _grid_suppress(bw_inv: np.ndarray) -> np.ndarray:
    """
    bw_inv: chữ+grid = trắng (255), nền = đen (0)
    Tạo mask đường kẻ ngang/dọc rồi xóa nhẹ mask khỏi ảnh.
    """
    h, w = bw_inv.shape[:2]

    # kernel ngang/dọc vừa phải để bắt lưới, KHÔNG bắt chữ
    k_h = max(25, w // 40)   # ví dụ w=1500 => ~37
    k_v = max(25, h // 40)

    horiz = cv2.morphologyEx(
        bw_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1)),
        iterations=1
    )
    vert = cv2.morphologyEx(
        bw_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v)),
        iterations=1
    )

    grid = cv2.bitwise_or(horiz, vert)

    # làm mỏng grid mask để giảm “ăn chữ”
    grid = cv2.erode(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)), iterations=1)

    # xóa grid: giữ lại chữ (chữ thường dày hơn lưới)
    cleaned = cv2.bitwise_and(bw_inv, cv2.bitwise_not(grid))
    return cleaned


def _preprocess(img_bgr: np.ndarray, scale: float = 3.0) -> Tuple[np.ndarray, Dict[str, Any]]:
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    if scale != 1.0:
        gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)

    corr = _deskew_banding(gray)

    # tăng tương phản nhẹ
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    g = clahe.apply(corr)

    # denoise nhẹ
    g = cv2.GaussianBlur(g, (3, 3), 0)

    # binarize: nền trắng -> 0/255
    bw = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31, 11
    )

    # invert để dễ bắt grid (grid trắng)
    bw_inv = 255 - bw

    # suppress grid
    bw_inv_clean = _grid_suppress(bw_inv)

    # trả về dạng Tesseract thích: chữ đen nền trắng
    out = 255 - bw_inv_clean

    meta = {"scale": scale, "shape": out.shape}
    return out, meta


def _symbols_ok(text: str) -> bool:
    if not text:
        return False
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-=" for ch in text)
    # chống trường hợp toàn "===="
    eq = text.count("=")
    return (digits >= 10) and (ops >= 2) and (eq <= 60)


def run_ocr(image_path: str, debug_dir: str | None = None, also_save_to: str | None = None) -> Dict[str, Any]:
    cmd = _find_tesseract_cmd()
    if cmd:
        pytesseract.pytesseract.tesseract_cmd = cmd

    img = cv2.imread(image_path)
    if img is None:
        return {"engine": "tesseract_math_v4", "text": "", "lines": [], "confidence": 0.0, "symbols_ok": False, "error": f"Cannot read image: {image_path}"}

    proc, meta = _preprocess(img, scale=3.0)

    base = os.path.splitext(os.path.basename(image_path))[0]

    saved_paths = []
    if debug_dir:
        os.makedirs(debug_dir, exist_ok=True)
        p = os.path.join(debug_dir, f"dbg_proc_{base}.png")
        ok = cv2.imwrite(p, proc)
        saved_paths.append((p, ok))

    if also_save_to:
        os.makedirs(also_save_to, exist_ok=True)
        p2 = os.path.join(also_save_to, f"v4_out_{base}.png")
        ok2 = cv2.imwrite(p2, proc)
        saved_paths.append((p2, ok2))

    text = pytesseract.image_to_string(proc, lang="eng", config=TESS_CONFIG).replace("\r\n", "\n").strip()

    data = pytesseract.image_to_data(proc, lang="eng", config=TESS_CONFIG, output_type=pytesseract.Output.DICT)
    confs = []
    for c in data.get("conf", []):
        try:
            v = float(c)
            if v >= 0:
                confs.append(v)
        except Exception:
            pass
    conf = float(np.mean(confs) / 100.0) if confs else 0.0

    lines = [ln.strip() for ln in text.split("\n") if ln.strip()]

    return {
        "engine": "tesseract_math_v4",
        "text": text,
        "lines": lines,
        "confidence": conf,
        "symbols_ok": _symbols_ok(text),
        "meta": meta,
        "saved": saved_paths,   # list of (path, True/False)
        "error": None,
    }

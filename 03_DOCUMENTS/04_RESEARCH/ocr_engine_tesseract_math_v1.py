from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any, List, Tuple
import re
import cv2
import numpy as np
import pytesseract

# Nếu thầy đã chạy được "tesseract --version" thì thường không cần dòng dưới.
# Nhưng nếu máy nào PATH chập chờn, có thể set thẳng:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


@dataclass
class OcrResult:
    text: str
    confidence: float
    symbols_ok: bool
    lines: List[str]
    debug: Dict[str, Any]


_ALLOWED = set("0123456789+-=() \n\r\t")
_ALLOWED_RE = re.compile(r"^[0-9\+\-\=\(\)\s]+$")


def _symbols_ok(text: str) -> bool:
    # Cho phép 1 ít ký tự lạ, nhưng nếu quá nhiều thì coi là hỏng.
    if not text:
        return False
    bad = sum(1 for ch in text if ch not in _ALLOWED)
    return (bad / max(1, len(text))) < 0.08


def _remove_grid_lines(bin_img: np.ndarray) -> np.ndarray:
    """
    bin_img: ảnh nhị phân (nền trắng, chữ đen) dtype uint8 {0,255}
    Mục tiêu: xóa lưới vở ngang/dọc để tesseract khỏi đọc thành =====
    """
    inv = 255 - bin_img  # chữ/line thành trắng trên nền đen cho dễ morphology

    h, w = inv.shape[:2]
    # Kernel dài để bắt đường kẻ
    hk = max(20, w // 25)
    vk = max(20, h // 25)

    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1))
    vertical_kernel   = cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk))

    # Lấy mask đường kẻ
    hor = cv2.morphologyEx(inv, cv2.MORPH_OPEN, horizontal_kernel, iterations=1)
    ver = cv2.morphologyEx(inv, cv2.MORPH_OPEN, vertical_kernel, iterations=1)

    lines_mask = cv2.bitwise_or(hor, ver)

    # Xóa đường kẻ bằng inpaint nhẹ (rẻ)
    # mask inpaint cần {0,255} trên ảnh gốc (bin_img) => dùng lines_mask đảo lại tương ứng
    mask = lines_mask
    # Inpaint trên ảnh xám trước khi nhị phân thường tốt hơn, nhưng ta giữ đơn giản:
    cleaned = cv2.inpaint(bin_img, mask, 1, cv2.INPAINT_TELEA)
    return cleaned


def _preprocess(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, Any]]:
    # 1) grayscale
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    # 2) upscale (giúp chữ viết tay rõ hơn)
    gray = cv2.resize(gray, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)

    # 3) blur nhẹ
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # 4) adaptive threshold: nền trắng, chữ đen
    bin_img = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        35, 10
    )

    # 5) remove grid lines
    cleaned = _remove_grid_lines(bin_img)

    # 6) dilate rất nhẹ để nét chữ liền hơn
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    cleaned = cv2.dilate(cleaned, kernel, iterations=1)

    dbg = {
        "preprocess": "adaptive+remove_grid+dilate",
        "shape": cleaned.shape
    }
    return cleaned, dbg


def run_ocr(image_path: str, save_debug_path: str | None = None) -> Dict[str, Any]:
    img = cv2.imread(image_path)
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "lines": [], "debug": {"error": "IMG_READ_FAIL"}}

    proc, dbg = _preprocess(img)

    if save_debug_path:
        cv2.imwrite(save_debug_path, proc)

    # Tesseract config: ép đọc dạng math
    config = (
        "--oem 1 "
        "--psm 6 "
        "-c preserve_interword_spaces=1 "
        "-c tessedit_char_whitelist=0123456789+-=()"
    )

    text = pytesseract.image_to_string(proc, lang="eng", config=config)

    # Confidence: lấy trung bình conf của các token (lọc -1)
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

    result = OcrResult(
        text=text,
        confidence=confidence,
        symbols_ok=_symbols_ok(text),
        lines=lines,
        debug={**dbg, "config": config, "lines_len": len(lines)}
    )
    return {
        "text": result.text,
        "confidence": result.confidence,
        "symbols_ok": result.symbols_ok,
        "lines": result.lines,
        "debug": result.debug,
    }

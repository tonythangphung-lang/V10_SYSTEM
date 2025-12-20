# ocr_engine_tesseract_line_v1.py
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict, Any, Tuple, Optional
from pathlib import Path
import re

import cv2
import numpy as np
import pytesseract


# =========================
# Config (safe, no-quote issue)
# =========================

# whitelist: KHÔNG dùng dấu nháy để tránh lỗi shlex "No closing quotation"
TESS_WHITELIST = "0123456789+-=()[]xX:.,/ "


@dataclass
class LineOCR:
    idx: int
    y1: int
    y2: int
    conf: float
    text: str
    has_eq: bool
    looks_math: bool


def _ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def _clahe(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)


def _light_deskew(gray: np.ndarray) -> Tuple[np.ndarray, float]:
    """
    Deskew nhẹ dựa trên minAreaRect của điểm chữ (sau threshold).
    Nếu không đủ điểm -> bỏ qua.
    """
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    _, bw = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    coords = np.column_stack(np.where(bw > 0))
    if coords.shape[0] < 2000:
        return gray, 0.0

    rect = cv2.minAreaRect(coords)
    angle = rect[-1]
    # OpenCV trả angle kiểu [-90, 0)
    if angle < -45:
        angle = -(90 + angle)
    else:
        angle = -angle

    if abs(angle) < 0.3:  # nhỏ quá thì khỏi xoay
        return gray, 0.0

    (h, w) = gray.shape[:2]
    M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
    rot = cv2.warpAffine(gray, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return rot, float(angle)


def _remove_grid_soft(gray: np.ndarray) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Triệt lưới theo kiểu 'soft': trích line ngang/dọc rồi trừ khỏi ảnh xám.
    Không "tẩy mạnh" để tránh bay chữ.
    """
    dbg: Dict[str, Any] = {}
    # làm nổi biên nhẹ để line rõ hơn
    blur = cv2.GaussianBlur(gray, (3, 3), 0)

    # bin để tìm lưới
    _, bw = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    h, w = bw.shape[:2]

    # kernel theo kích thước ảnh (thầy có giấy kẻ ô: line dài)
    k_h = max(30, w // 30)  # ngang dài
    k_v = max(30, h // 30)  # dọc dài

    horiz = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1)))
    vert  = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v)))

    grid = cv2.addWeighted(horiz, 0.6, vert, 0.6, 0.0)  # đừng 1.0 để tránh ăn chữ
    grid = cv2.GaussianBlur(grid, (3, 3), 0)

    # Trừ grid khỏi gray: grid đang là trắng trên nền đen? (vì bw là INV)
    # Ta chuyển grid về "mask" rồi trừ nhẹ
    grid_mask = (grid > 0).astype(np.uint8) * 255

    clean = gray.copy()
    # giảm tác động grid bằng cách chỉ làm sáng vùng grid một chút
    clean = cv2.add(clean, (grid_mask // 3))  # /3 là "soft"

    dbg["k_h"] = k_h
    dbg["k_v"] = k_v
    return clean, dbg


def _binarize_for_lines(gray: np.ndarray) -> np.ndarray:
    """
    Tạo ảnh nhị phân INV (chữ trắng trên nền đen) để chiếu ngang.
    """
    g = cv2.GaussianBlur(gray, (3, 3), 0)
    # adaptive có thể tốt hơn OTSU khi ánh sáng không đều
    bw = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        31, 12
    )
    # làm sạch hạt nhỏ
    bw = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)))
    return bw


def _segment_lines_by_projection(bw_inv: np.ndarray) -> List[Tuple[int, int]]:
    """
    Segment dòng bằng horizontal projection trên ảnh INV (chữ=255).
    Trả về list (y1, y2).
    """
    h, w = bw_inv.shape[:2]
    row_sum = (bw_inv > 0).sum(axis=1)  # số pixel chữ mỗi hàng

    # threshold động: lấy theo bề ngang ảnh
    thr = max(25, int(w * 0.01))  # 1% bề ngang
    is_text = row_sum > thr

    bands: List[Tuple[int, int]] = []
    y = 0
    while y < h:
        if not is_text[y]:
            y += 1
            continue
        y1 = y
        while y < h and is_text[y]:
            y += 1
        y2 = y

        # lọc band quá mỏng
        if (y2 - y1) >= 10:
            bands.append((y1, y2))

    # merge band gần nhau (đứt nét do threshold)
    merged: List[Tuple[int, int]] = []
    for (a, b) in bands:
        if not merged:
            merged.append((a, b))
            continue
        pa, pb = merged[-1]
        if a - pb <= 6:
            merged[-1] = (pa, b)
        else:
            merged.append((a, b))

    # nới biên chút để không cắt cụt dấu '-'
    out: List[Tuple[int, int]] = []
    for (a, b) in merged:
        a2 = max(0, a - 4)
        b2 = min(h, b + 4)
        if (b2 - a2) >= 12:
            out.append((a2, b2))
    return out


def _tess_conf_and_text(img_gray: np.ndarray, psm: int = 7) -> Tuple[float, str]:
    """
    OCR + conf trung bình token.
    Conf lấy từ image_to_data.
    """
    # config string an toàn: không có dấu nháy
    cfg = f"--oem 3 --psm {psm} -l eng -c tessedit_char_whitelist={TESS_WHITELIST} -c preserve_interword_spaces=1"

    data = pytesseract.image_to_data(img_gray, output_type=pytesseract.Output.DICT, config=cfg)

    texts = data.get("text", [])
    confs = data.get("conf", [])

    pairs = []
    for t, c in zip(texts, confs):
        t = (t or "").strip()
        if not t:
            continue
        try:
            c = float(c)
        except Exception:
            continue
        if c < 0:
            continue
        pairs.append((t, c))

    # Text chuẩn: dùng image_to_string để gọn hơn
    raw = pytesseract.image_to_string(img_gray, config=cfg)
    text = raw.replace("\r", "").strip()

    if not pairs:
        return 0.0, text

    # conf trung bình theo token
    conf = float(sum(c for _, c in pairs) / len(pairs)) / 100.0  # tesseract conf 0..100
    return conf, text


def _normalize_line_for_ocr(bw_inv_line: np.ndarray) -> np.ndarray:
    """
    Chuẩn hoá line crop: đưa về nền trắng chữ đen cho tesseract.
    """
    # bw_inv_line: chữ trắng 255 nền đen 0
    # invert -> chữ đen nền trắng
    bw = cv2.bitwise_not(bw_inv_line)
    # enlarge 2x cho chữ rõ
    bw = cv2.resize(bw, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
    return bw


def run_ocr(image_path: str, debug_dir: Optional[str] = None) -> Dict[str, Any]:
    """
    OCR theo chiến lược:
    - grid soft remove
    - binarize INV
    - segment line bằng chiếu ngang
    - OCR từng dòng (psm7)
    """
    img_path = Path(image_path)
    if not img_path.exists():
        return {"engine": "tesseract_line_v1", "error": f"NOT_FOUND: {image_path}"}

    dbg_path = Path(debug_dir) if debug_dir else None
    if dbg_path:
        _ensure_dir(dbg_path)

    bgr = cv2.imread(str(img_path), cv2.IMREAD_COLOR)
    if bgr is None:
        return {"engine": "tesseract_line_v1", "error": f"READ_FAIL: {image_path}"}

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    gray = _clahe(gray)

    gray, angle = _light_deskew(gray)
    clean, grid_dbg = _remove_grid_soft(gray)

    bw_inv = _binarize_for_lines(clean)
    bands = _segment_lines_by_projection(bw_inv)

    # Debug save main stages
    if dbg_path:
        cv2.imwrite(str(dbg_path / f"v1_gray_{img_path.stem}.png"), gray)
        cv2.imwrite(str(dbg_path / f"v1_clean_{img_path.stem}.png"), clean)
        cv2.imwrite(str(dbg_path / f"v1_bwInv_{img_path.stem}.png"), bw_inv)

    lines: List[LineOCR] = []
    for i, (y1, y2) in enumerate(bands):
        crop_inv = bw_inv[y1:y2, :]
        # bỏ những crop quá trống (nhiều khi band do nhiễu)
        density = float((crop_inv > 0).mean())
        if density < 0.002:  # quá ít mực
            continue

        norm = _normalize_line_for_ocr(crop_inv)
        conf, text = _tess_conf_and_text(norm, psm=7)

        # Heuristic: dòng có "=" & có số
        has_eq = ("=" in text)
        has_digit = bool(re.search(r"\d", text))
        has_op = bool(re.search(r"[+\-]", text))
        looks_math = has_digit and (has_eq or has_op)

        lines.append(LineOCR(
            idx=i, y1=y1, y2=y2,
            conf=conf, text=text,
            has_eq=has_eq, looks_math=looks_math
        ))

        if dbg_path:
            cv2.imwrite(str(dbg_path / f"line_{img_path.stem}_{i:02d}_{y1}_{y2}.png"), norm)

    # Tổng hợp
    if lines:
        conf_avg = float(sum(l.conf for l in lines) / len(lines))
        conf_math = [l.conf for l in lines if l.looks_math]
        conf_math_avg = float(sum(conf_math) / len(conf_math)) if conf_math else 0.0
    else:
        conf_avg = 0.0
        conf_math_avg = 0.0

    eq_lines = [l for l in lines if l.has_eq and l.looks_math]
    equations_total = len(eq_lines)

    # symbols_ok: nếu có ít nhất 1 dòng toán “trông hợp lý”
    symbols_ok = any(l.looks_math for l in lines)

    # text full: ghép các dòng math
    math_text = "\n".join(l.text for l in lines if l.looks_math)

    return {
        "engine": "tesseract_line_v1",
        "error": None,
        "deskew_angle": angle,
        "grid_dbg": grid_dbg,
        "lines_total_detected": len(bands),
        "lines_total_kept": len(lines),
        "lines_math_kept": sum(1 for l in lines if l.looks_math),
        "equations_total": equations_total,
        "confidence": conf_math_avg if conf_math_avg > 0 else conf_avg,
        "symbols_ok": bool(symbols_ok),
        "text": math_text,
        "lines": [
            {
                "idx": l.idx,
                "y1": l.y1, "y2": l.y2,
                "conf": l.conf,
                "has_eq": l.has_eq,
                "looks_math": l.looks_math,
                "text": l.text
            }
            for l in lines
        ],
    }

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

import cv2
import pytesseract


WHITELIST = "0123456789+-=()xX"


def _ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def _remove_grid_lines(bin_img: Any) -> Any:
    """
    bin_img: ảnh nhị phân 0/255 (chữ đen nền trắng hoặc ngược đều được)
    Mục tiêu: xóa các đường kẻ ngang/dọc (ô ly) bằng morphology.
    """
    # Chuẩn hóa: chữ đen nền trắng cho dễ xử lý
    # Nếu nền đang đen (nhiều pixel 0) thì invert
    if cv2.countNonZero(bin_img) < (bin_img.size // 2):
        bin_img = cv2.bitwise_not(bin_img)

    h, w = bin_img.shape[:2]

    # Tách line ngang
    hor_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (max(30, w // 20), 1))
    detect_h = cv2.morphologyEx(bin_img, cv2.MORPH_OPEN, hor_kernel, iterations=1)

    # Tách line dọc
    ver_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, max(30, h // 20)))
    detect_v = cv2.morphologyEx(bin_img, cv2.MORPH_OPEN, ver_kernel, iterations=1)

    grid = cv2.bitwise_or(detect_h, detect_v)

    # Xóa grid khỏi ảnh
    cleaned = cv2.subtract(bin_img, grid)

    # Làm dày chữ nhẹ lại (để OCR ăn chữ)
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_CLOSE, k, iterations=1)

    return cleaned


def _crop_to_ink(img_bin: Any) -> Tuple[Any, Tuple[int, int, int, int]]:
    """
    Crop vùng có 'mực' (chữ). Trả về (cropped, (x,y,w,h)).
    """
    # đảm bảo chữ là pixel trắng trên nền đen để tìm contour dễ
    inv = cv2.bitwise_not(img_bin)

    # lấy contour lớn nhất
    cnts, _ = cv2.findContours(inv, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        h, w = img_bin.shape[:2]
        return img_bin, (0, 0, w, h)

    cnt = max(cnts, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(cnt)

    # nới biên để không cắt mất chữ
    pad = 12
    H, W = img_bin.shape[:2]
    x2 = max(0, x - pad)
    y2 = max(0, y - pad)
    x3 = min(W, x + w + pad)
    y3 = min(H, y + h + pad)

    return img_bin[y2:y3, x2:x3], (x2, y2, x3 - x2, y3 - y2)


def _preprocess_for_handwriting_math(img_bgr: Any) -> Any:
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    # phóng to
    gray = cv2.resize(gray, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_CUBIC)

    # denoise nhẹ
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # nhị phân hoá (Otsu) — tốt cho giấy vở
    _, bin_img = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # khử ô ly
    cleaned = _remove_grid_lines(bin_img)

    # crop vùng có mực
    cropped, _bbox = _crop_to_ink(cleaned)

    return cropped


def run_ocr(image_path: str, debug_dir: str | None = None) -> Dict[str, Any]:
    p = Path(image_path)
    img = cv2.imread(str(p))
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "lines": [], "error": "READ_FAIL"}

    proc = _preprocess_for_handwriting_math(img)

    # debug: lưu ảnh đã xử lý để thầy mở xem (rất quan trọng)
    if debug_dir:
        dd = Path(debug_dir)
        _ensure_dir(dd)
        outp = dd / f"dbg_proc_{p.stem}.png"
        cv2.imwrite(str(outp), proc)

    # OCR config:
    # - psm 6: assume 1 block of text (thường ổn cho bài làm)
    # - whitelist: ưu tiên toán cơ bản
    config = (
        "--oem 1 --psm 6 "
        f"-c tessedit_char_whitelist={WHITELIST} "
        "-c preserve_interword_spaces=1"
    )

    data = pytesseract.image_to_data(proc, output_type=pytesseract.Output.DICT, config=config)

    n = len(data.get("text", []))
    lines_map = {}
    confs_map = {}

    for i in range(n):
        w = (data["text"][i] or "").strip()
        try:
            c = float(data["conf"][i])
        except Exception:
            c = -1.0

        if not w:
            continue
        if c < 0:
            continue

        key = (data["block_num"][i], data["par_num"][i], data["line_num"][i])
        lines_map.setdefault(key, []).append(w)
        confs_map.setdefault(key, []).append(c)

    lines = []
    conf_all = []

    for key in sorted(lines_map.keys()):
        t = " ".join(lines_map[key]).strip()
        if not t:
            continue
        cs = confs_map.get(key, [])
        cmean = (sum(cs) / len(cs)) if cs else 0.0
        lines.append({"text": t, "confidence": round(cmean / 100.0, 3)})
        conf_all.extend(cs)

    text = "\n".join([x["text"] for x in lines]).strip()
    conf = (sum(conf_all) / len(conf_all) / 100.0) if conf_all else 0.0

    # symbols_ok: đừng quá dễ dãi như v2; cần có số thật sự
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-=xX()" for ch in text)
    symbols_ok = (digits >= 12 and ops >= 5)

    return {
        "text": text,
        "confidence": round(conf, 3),
        "symbols_ok": bool(symbols_ok),
        "lines": lines,
        "error": None
    }

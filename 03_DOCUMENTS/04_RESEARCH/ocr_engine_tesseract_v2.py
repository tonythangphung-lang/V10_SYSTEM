from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

import cv2
import pytesseract


WHITELIST = "0123456789+-=()xX"


def _preprocess_for_math(img_bgr):
    # 1) gray
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    # 2) enlarge (tesseract ăn chữ tốt hơn)
    gray = cv2.resize(gray, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)

    # 3) denoise nhẹ
    gray = cv2.bilateralFilter(gray, 9, 75, 75)

    # 4) adaptive threshold (đẩy chữ lên, giảm ảnh hưởng ô ly)
    thr = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31, 7
    )
    return thr


def run_ocr(image_path: str) -> Dict[str, Any]:
    p = Path(image_path)
    img = cv2.imread(str(p))
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "lines": [], "error": "READ_FAIL"}

    proc = _preprocess_for_math(img)

    # Tesseract config: ép chỉ nhận ký tự toán cơ bản
    config = (
        "--oem 1 --psm 6 "
        f"-c tessedit_char_whitelist={WHITELIST} "
        "-c preserve_interword_spaces=1"
    )

    data = pytesseract.image_to_data(proc, output_type=pytesseract.Output.DICT, config=config)

    # Gom words theo line_num
    n = len(data.get("text", []))
    lines_map = {}  # (block, par, line) -> list[str]
    confs_map = {}  # (block, par, line) -> list[float]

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

    # symbols_ok: nếu có đủ số/toán tử cơ bản
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in "+-=xX()" for ch in text)
    symbols_ok = (digits >= 8 and ops >= 3)

    return {
        "text": text,
        "confidence": round(conf, 3),
        "symbols_ok": bool(symbols_ok),
        "lines": lines
    }

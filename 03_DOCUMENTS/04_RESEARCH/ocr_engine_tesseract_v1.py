# ocr_engine_tesseract_v1.py
from pathlib import Path
import cv2
import pytesseract
import re

def _preprocess(img_bgr):
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    thr = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 7
    )
    return thr

def run_ocr(image_path: str):
    img = cv2.imread(image_path)
    if img is None:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "error": "IMAGE_READ_FAIL"}

    proc = _preprocess(img)

    # PSM 6: assume a block of text (good for worksheets)
    config = r"--oem 1 --psm 6 -l eng"
    text = pytesseract.image_to_string(proc, config=config) or ""
    text = text.strip()

    # rough confidence via data (optional but useful)
    try:
        data = pytesseract.image_to_data(proc, config=config, output_type=pytesseract.Output.DICT)
        confs = []
        for c in data.get("conf", []):
            try:
                c = float(c)
                if c >= 0:
                    confs.append(c)
            except:
                pass
        confidence = (sum(confs) / len(confs)) / 100.0 if confs else 0.0
    except:
        confidence = 0.0

    # quick symbol sanity
    equals_count = text.count("=")
    symbols_ok = bool(re.search(r"[0-9\+\-\=\(\)]", text)) and (equals_count >= 1)

    return {
        "text": text,
        "confidence": round(float(confidence), 4),
        "symbols_ok": bool(symbols_ok),
        "equals_count": int(equals_count),
        "engine": "tesseract_v1",
    }

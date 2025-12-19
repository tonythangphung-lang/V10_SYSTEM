# ocr_engine_tesseract_nocv_v1.py
from PIL import Image, ImageOps, ImageFilter
import pytesseract
import re

def _preprocess(pil_img: Image.Image) -> Image.Image:
    # grayscale + tăng tương phản nhẹ + sharpen
    img = ImageOps.grayscale(pil_img)
    img = ImageOps.autocontrast(img)
    img = img.filter(ImageFilter.SHARPEN)
    return img

def run_ocr(image_path: str):
    try:
        pil = Image.open(image_path)
    except Exception as e:
        return {"text": "", "confidence": 0.0, "symbols_ok": False, "error": f"IMAGE_OPEN_FAIL: {e}"}

    img = _preprocess(pil)

    # block text
    config = r"--oem 1 --psm 6 -l eng"
    text = pytesseract.image_to_string(img, config=config) or ""
    text = text.strip()

    # rough confidence
    try:
        data = pytesseract.image_to_data(img, config=config, output_type=pytesseract.Output.DICT)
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

    equals_count = text.count("=")
    symbols_ok = bool(re.search(r"[0-9\+\-\=\(\)]", text)) and (equals_count >= 1)

    return {
        "text": text,
        "confidence": round(float(confidence), 4),
        "symbols_ok": bool(symbols_ok),
        "equals_count": int(equals_count),
        "engine": "tesseract_nocv_v1",
    }

# main_debug_ocr_tesseract_v1.py
from pathlib import Path
import json
from ocr_engine_tesseract_v1 import run_ocr

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]  # D:\V10_SYSTEM
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output"
OUT_DIR.mkdir(exist_ok=True)

def dump_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    for name in ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]:
        img_path = SAMPLE_DIR / name
        print(f"\n=== RUN: {img_path} ===")
        ocr = run_ocr(str(img_path))
        print("ENGINE:", ocr.get("engine"))
        print("CONF:", ocr.get("confidence"))
        print("EQUALS_COUNT:", ocr.get("equals_count", ocr.get("text","").count("=")))
        preview = (ocr.get("text","")[:200]).replace("\n", " \\n ")
        print("TEXT_PREVIEW:", preview)

        trace_id = f"TRACE_{name.replace('.jpg','')}"
        dump_json(OUT_DIR / f"ocr_raw_{trace_id}.json", ocr)

if __name__ == "__main__":
    main()

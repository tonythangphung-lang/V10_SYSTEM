from pathlib import Path
from ocr_engine_tesseract_v3 import run_ocr

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]  # D:\V10_SYSTEM
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output" / "debug_ocr_v3"

targets = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]

for name in targets:
    p = SAMPLE_DIR / name
    print("\n=== RUN:", p, "===")
    o = run_ocr(str(p), debug_dir=str(OUT_DIR))
    print("CONF:", o.get("confidence"))
    print("SYMBOLS_OK:", o.get("symbols_ok"))
    print("LINES:", len(o.get("lines", [])))
    preview = (o.get("text", "") or "")[:260].replace("\n", "\\n")
    print("TEXT_PREVIEW:", preview)

print("\n[DEBUG] Saved processed images to:", OUT_DIR)

# main_debug_phase01_ocr_real_v3.py
from __future__ import annotations

from pathlib import Path
import json

from ocr_engine_tesseract_math_v3 import run_ocr


ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]  # D:\V10_SYSTEM
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output"
DEBUG_DIR = OUT_DIR / "debug_ocr_v3"

print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT_V10_SYSTEM}")
print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
print(f"[DEBUG] OUT_DIR = {OUT_DIR}")

OUT_DIR.mkdir(parents=True, exist_ok=True)
DEBUG_DIR.mkdir(parents=True, exist_ok=True)

targets = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]
results = []

for name in targets:
    img_path = SAMPLE_DIR / name
    print(f"\n=== RUN: {img_path} ===")

    ocr = run_ocr(str(img_path), debug_dir=str(DEBUG_DIR))

    print(f"OCR_ENGINE: {ocr.get('engine')}")
    print(f"OCR_CONF: {ocr.get('confidence')}")
    print(f"OCR_SYMBOLS_OK: {ocr.get('symbols_ok')}")
    print(f"OCR_LINES: {len(ocr.get('lines', []))}")
    preview = (ocr.get("text", "")[:300] + " ...") if len(ocr.get("text", "")) > 300 else ocr.get("text", "")
    print("OCR_TEXT_PREVIEW:", preview)

    results.append({
        "image": str(img_path),
        "ocr": ocr,
    })

out_json = OUT_DIR / "debug_phase01_ocr_real_v3_results.json"
out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\n[DONE] Saved results to {out_json}")
print(f"[DEBUG] Saved processed images to: {DEBUG_DIR}")

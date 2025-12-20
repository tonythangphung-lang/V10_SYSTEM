# main_debug_phase01_ocr_real_v1.py do MINH TRI V3 code
from __future__ import annotations
from pathlib import Path
import json

from ocr_engine_tesseract_math_v1 import run_ocr
from auto_ok_gate_v2_3 import auto_ok_gate

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]  # D:\V10_SYSTEM
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def trace_id_from_path(p: Path) -> str:
    return f"TRACE_{p.stem}".replace("-", "_")

def main():
    targets = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]
    results = []

    print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT_V10_SYSTEM}")
    print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
    print(f"[DEBUG] OUT_DIR = {OUT_DIR}")

    for name in targets:
        img_path = SAMPLE_DIR / name
        tid = trace_id_from_path(img_path)

        print(f"\n=== RUN: {img_path} ===")
        dbg_img_path = OUT_DIR / f"dbg_clean_{tid}.png"

        ocr = run_ocr(str(img_path), save_debug_path=str(dbg_img_path))
        print("OCR_CONF:", round(ocr.get("confidence", 0.0), 3))
        print("OCR_SYMBOLS_OK:", ocr.get("symbols_ok"))
        print("OCR_LINES:", len(ocr.get("lines", []) or []))
        preview = (ocr.get("text") or "").replace("\n", "\\n")
        print("OCR_TEXT_PREVIEW:", preview[:250])

        auto = auto_ok_gate(ocr, min_equations_ok=6)
        print("AUTO_OK:", auto)

        record = {
            "trace_id": tid,
            "img": str(img_path),
            "ocr": {
                "confidence": ocr.get("confidence"),
                "symbols_ok": ocr.get("symbols_ok"),
                "lines_len": len(ocr.get("lines", []) or []),
                "text": ocr.get("text"),
                "debug": ocr.get("debug"),
                "debug_image": str(dbg_img_path),
            },
            "auto_ok": auto,
        }
        # lưu per-trace
        (OUT_DIR / f"ocr_raw_{tid}.json").write_text(json.dumps(record["ocr"], ensure_ascii=False, indent=2), encoding="utf-8")
        (OUT_DIR / f"auto_ok_{tid}.json").write_text(json.dumps(auto, ensure_ascii=False, indent=2), encoding="utf-8")

        results.append(record)

    (OUT_DIR / "debug_phase01_ocr_real_v1_results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    print("\n[DONE] Saved results to output/debug_phase01_ocr_real_v1_results.json")

if __name__ == "__main__":
    main()

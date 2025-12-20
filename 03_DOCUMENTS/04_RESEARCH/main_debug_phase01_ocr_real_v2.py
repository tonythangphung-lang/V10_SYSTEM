# main_debug_phase01_ocr_real_v2.py do Minh Trí V3 code

from __future__ import annotations
from pathlib import Path
import json

from ocr_engine_tesseract_math_v2 import run_ocr
from auto_ok_gate_v2_3 import auto_ok_gate

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def trace_id_from_path(p: Path) -> str:
    return f"TRACE_{p.stem}".replace("-", "_")

def main():
    targets = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]

    print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT_V10_SYSTEM}")
    print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
    print(f"[DEBUG] OUT_DIR = {OUT_DIR}")

    results = []
    for name in targets:
        img_path = SAMPLE_DIR / name
        tid = trace_id_from_path(img_path)

        print(f"\n=== RUN: {img_path} ===")
        dbg_img_path = OUT_DIR / f"dbg_clean_v2_{tid}.png"

        ocr = run_ocr(str(img_path), save_debug_path=str(dbg_img_path))
        print("OCR_CONF:", round(ocr.get("confidence", 0.0), 3))
        print("OCR_SYMBOLS_OK:", ocr.get("symbols_ok"))
        print("OCR_LINES:", len(ocr.get("lines", []) or []))
        preview = (ocr.get("text") or "").replace("\n", "\\n")
        print("OCR_TEXT_PREVIEW:", preview[:260])

        # tạm hạ min_equations_ok xuống 1 để xem “có ra được 1 phép tính thật chưa”
        auto = auto_ok_gate(ocr, min_equations_ok=1)
        print("AUTO_OK:", auto)

        results.append({"trace_id": tid, "ocr": ocr, "auto_ok": auto, "debug_image": str(dbg_img_path)})

    (OUT_DIR / "debug_phase01_ocr_real_v2_results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    print("\n[DONE] Saved results to output/debug_phase01_ocr_real_v2_results.json")

if __name__ == "__main__":
    main()

# main_debug_phase01_ocr_line_v1.py
from __future__ import annotations

import json
from pathlib import Path

from ocr_engine_tesseract_line_v1 import run_ocr


def main():
    # ROOT: D:\V10_SYSTEM (file đang nằm: ...\02_TASKLOADERS\PHASE01_V6_1\main_...)
    ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]
    SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"

    OUT_DIR = Path(__file__).resolve().parent / "output"
    DEBUG_DIR = OUT_DIR / "debug_ocr_line_v1"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    DEBUG_DIR.mkdir(parents=True, exist_ok=True)

    print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT_V10_SYSTEM}")
    print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
    print(f"[DEBUG] OUT_DIR = {OUT_DIR}")

    # Thử 3 ảnh mà thầy đang test
    targets = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]

    results = []
    for fn in targets:
        img_path = SAMPLE_DIR / fn
        print(f"\n=== RUN: {img_path} ===")
        r = run_ocr(str(img_path), debug_dir=str(DEBUG_DIR))
        results.append({"file": fn, "ocr": r})

        print(f"OCR_ENGINE: {r.get('engine')}")
        print(f"OCR_CONF: {r.get('confidence')}")
        print(f"OCR_SYMBOLS_OK: {r.get('symbols_ok')}")
        print(f"LINES_DETECTED: {r.get('lines_total_detected')}  LINES_KEPT: {r.get('lines_total_kept')}  LINES_MATH: {r.get('lines_math_kept')}")
        print(f"EQUATIONS_TOTAL: {r.get('equations_total')}")
        txt = (r.get("text") or "").replace("\n", "\\n")
        print(f"OCR_TEXT_PREVIEW: {txt[:220]}")

        # in thêm 5 dòng OCR tốt nhất (conf cao) để thầy nhìn trực quan
        lines = r.get("lines") or []
        lines_sorted = sorted(lines, key=lambda x: float(x.get("conf") or 0), reverse=True)[:5]
        if lines_sorted:
            print("[TOP_LINES]")
            for it in lines_sorted:
                t = (it.get("text") or "").strip().replace("\n", " ")
                print(f"  - conf={it.get('conf'):.3f} y={it.get('y1')}-{it.get('y2')} math={it.get('looks_math')} eq={it.get('has_eq')} :: {t[:120]}")

    out_json = OUT_DIR / "debug_phase01_ocr_line_v1_results.json"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to: {out_json}")
    print(f"[DEBUG] Debug images folder: {DEBUG_DIR}")


if __name__ == "__main__":
    main()

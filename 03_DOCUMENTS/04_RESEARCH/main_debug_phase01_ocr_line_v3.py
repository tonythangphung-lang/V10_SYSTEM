# main_debug_phase01_ocr_line_v3.py
from __future__ import annotations

from pathlib import Path
import json

from ocr_engine_tesseract_line_v3 import run_ocr


def detect_orient_k90_stub(_img_path: str) -> int:
    """
    Tạm thời: để 0 cho IMG_014 (đúng hướng),
    sau thầy có thể nối lại module ORIENT_K90 hiện có.
    """
    return 0


def main():
    root = Path(r"D:\V10_SYSTEM")
    sample_dir = root / "sample_images"
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[DEBUG] ROOT_V10_SYSTEM = {root}")
    print(f"[DEBUG] SAMPLE_DIR = {sample_dir} exists={sample_dir.exists()}")
    print(f"[DEBUG] OUT_DIR = {out_dir}")

    img_names = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]
    results = []

    for name in img_names:
        img_path = sample_dir / name
        print(f"\n=== RUN: {img_path} ===")

        orient_k90 = detect_orient_k90_stub(str(img_path))

        debug_dir = out_dir / "debug_ocr_line_v3" / Path(name).stem
        debug_dir.mkdir(parents=True, exist_ok=True)

        r = run_ocr(str(img_path), orient_k90=orient_k90, debug_dir=str(debug_dir))

        print(f"OCR_ENGINE: {r['engine']}")
        print(f"ORIENT_K90: {orient_k90}")
        print(f"OCR_CONF: {r['confidence']:.3f}")
        print(f"OCR_SYMBOLS_OK: {r['symbols_ok']}")
        print(f"LINES_TOTAL: {r['lines_total']}  LINES_KEPT: {r['lines_kept']}  LINES_MATH: {r['lines_math']}")
        print(f"EQUATIONS_TOTAL: {len(r['equations'])}")
        preview = (r["text"][:300] + "...") if len(r["text"]) > 300 else r["text"]
        print("TEXT_PREVIEW:")
        print(preview)

        results.append({"image": str(img_path), **r})

    out_json = out_dir / "debug_phase01_ocr_line_v3_results.json"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to: {out_json}")
    print(f"[DEBUG] Debug images folder: {out_dir / 'debug_ocr_line_v3'}")


if __name__ == "__main__":
    main()

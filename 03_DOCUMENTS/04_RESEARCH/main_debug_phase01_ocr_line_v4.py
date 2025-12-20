import json
from pathlib import Path
from ocr_engine_tesseract_line_v4 import run_ocr

def main():
    root = Path(r"D:\V10_SYSTEM")
    sample_dir = root / "sample_images"
    out_dir = Path(r"D:\V10_SYSTEM\02_TASKLOADERS\PHASE01_V6_1\output")
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[DEBUG] ROOT_V10_SYSTEM = {root}")
    print(f"[DEBUG] SAMPLE_DIR = {sample_dir} exists={sample_dir.exists()}")
    print(f"[DEBUG] OUT_DIR = {out_dir}")

    imgs = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]
    results = []

    debug_dir = out_dir / "debug_ocr_line_v4"
    debug_dir.mkdir(parents=True, exist_ok=True)

    for name in imgs:
        img_path = sample_dir / name
        print(f"\n=== RUN: {img_path} ===")
        r = run_ocr(str(img_path), debug_dir=str(debug_dir))
        print(f"OCR_ENGINE: {r['engine']}")
        print(f"OCR_CONF: {r['conf']:.3f}")
        print(f"OCR_SYMBOLS_OK: {r['symbols_ok']}")
        print(f"LINES_TOTAL: {r['lines_total']}  LINES_KEPT: {r['lines_kept']}")
        print(f"EQUATIONS_TOTAL: {r['equations_total']}")
        print("TEXT_PREVIEW:")
        print(r["preview"])
        results.append({"image": name, **r})

    out_json = out_dir / "debug_phase01_ocr_line_v4_results.json"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to: {out_json}")
    print(f"[DEBUG] Debug images folder: {debug_dir}")

if __name__ == "__main__":
    main()

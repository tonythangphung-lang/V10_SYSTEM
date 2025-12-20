# main_debug_phase01_ocr_real_v5.py
from pathlib import Path
import json
import traceback

from ocr_engine_tesseract_math_v5 import run_ocr


def get_root_v10_system() -> Path:
    # file đang nằm ở: D:\V10_SYSTEM\02_TASKLOADERS\PHASE01_V6_1\...
    # parents[2] -> D:\V10_SYSTEM
    return Path(__file__).resolve().parents[2]


def main():
    root = get_root_v10_system()
    sample_dir = root / "sample_images"
    out_dir = Path(__file__).resolve().parent / "output"
    debug_dir = out_dir / "debug_ocr_v5"

    print(f"[DEBUG] ROOT_V10_SYSTEM = {root}")
    print(f"[DEBUG] SAMPLE_DIR = {sample_dir} exists={sample_dir.exists()}")
    print(f"[DEBUG] OUT_DIR = {out_dir}")

    out_dir.mkdir(exist_ok=True, parents=True)
    debug_dir.mkdir(exist_ok=True, parents=True)

    targets = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]

    results = []
    for fn in targets:
        img_path = sample_dir / fn
        print(f"\n=== RUN: {img_path} ===")
        try:
            r = run_ocr(str(img_path), debug_dir=str(debug_dir))
            print(f"OCR_ENGINE: {r.get('engine')}")
            print(f"OCR_CONF: {r.get('confidence')}")
            print(f"OCR_SYMBOLS_OK: {r.get('symbols_ok')}")
            preview = (r.get("text") or "")[:400].replace("\n", "\\n")
            print(f"OCR_TEXT_PREVIEW: {preview}")
            results.append({"image": str(img_path), **r})
        except Exception as e:
            err = {
                "image": str(img_path),
                "error": str(e),
                "traceback": traceback.format_exc()
            }
            print("[ERROR] OCR crashed:", err["error"])
            results.append(err)

    save_path = out_dir / "debug_phase01_ocr_real_v5_results.json"
    save_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to {save_path}")
    print(f"[DEBUG] Debug folder: {debug_dir}")


if __name__ == "__main__":
    main()

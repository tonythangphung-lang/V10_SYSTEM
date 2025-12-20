import json
from pathlib import Path

from ocr_engine_tesseract_line_v2 import run_ocr

ROOT = Path(r"D:\V10_SYSTEM")
SAMPLE_DIR = ROOT / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output"


def main():
    print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT}")
    print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
    print(f"[DEBUG] OUT_DIR = {OUT_DIR}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    imgs = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]
    results = []

    for name in imgs:
        img_path = SAMPLE_DIR / name
        print(f"\n=== RUN: {img_path} ===")

        debug_dir = OUT_DIR / "debug_ocr_line_v2" / name.replace(".jpg", "")
        r = run_ocr(str(img_path), debug_dir=str(debug_dir))

        print(f"OCR_ENGINE: {r['engine']}")
        print(f"ORIENT_K90: {r['orientation_k90']}  (0=0°,1=90°CW,2=180°,3=90°CCW)")
        print(f"OCR_CONF: {r['confidence']:.3f}")
        print(f"OCR_SYMBOLS_OK: {r['symbols_ok']}")
        print(f"LINES_DETECTED: {r['lines_detected']}  LINES_KEPT: {r['lines_kept']}")
        print(f"EQUATIONS_TOTAL: {r['equations_total']}")
        print("TEXT_PREVIEW:\n" + (r["text_preview"] or ""))

        # show top lines by conf
        top = sorted(r["debug_lines"], key=lambda x: -x["conf"])[:10]
        print("[TOP_LINES]")
        for it in top:
            x0, y0, x1, y1 = it["bbox"]
            print(f"  - conf={it['conf']:.3f} psm={it['psm']} keep={it['keep']} "
                  f"bbox=({x0},{y0})-({x1},{y1}) :: {it['text']}")

        results.append(r)

    out_json = OUT_DIR / "debug_phase01_ocr_line_v2_results.json"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to: {out_json}")
    print(f"[DEBUG] Debug images folder: {OUT_DIR / 'debug_ocr_line_v2'}")


if __name__ == "__main__":
    main()

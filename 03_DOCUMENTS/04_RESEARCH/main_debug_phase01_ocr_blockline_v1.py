import json
from pathlib import Path
from ocr_engine_tesseract_blockline_v1 import run_ocr

ROOT = Path(r"D:\V10_SYSTEM")
SAMPLE_DIR = ROOT / "sample_images"
OUT_DIR = ROOT / r"02_TASKLOADERS\PHASE01_V6_1\output"

def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT}")
    print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
    print(f"[DEBUG] OUT_DIR = {OUT_DIR}")

    imgs = ["IMG_014.jpg", "IMG_015.jpg", "IMG_016.jpg"]
    results = []

    debug_dir = OUT_DIR / "debug_ocr_blockline_v1"
    debug_dir.mkdir(parents=True, exist_ok=True)

    for name in imgs:
        p = SAMPLE_DIR / name
        print(f"\n=== RUN: {p} ===")
        one_debug = debug_dir / name.replace(".jpg", "")
        one_debug.mkdir(parents=True, exist_ok=True)

        r = run_ocr(str(p), debug_dir=str(one_debug))
        print("OCR_ENGINE: tesseract_blockline_v1")
        print(f"OCR_CONF: {r['confidence']:.3f}")
        print(f"OCR_SYMBOLS_OK: {r['symbols_ok']}")
        print(f"LINES_TOTAL: {len(r['lines'])}")
        print("TEXT_PREVIEW:", (r["text"][:220] + " ...") if len(r["text"]) > 220 else r["text"])

        # show top lines by conf
        top = sorted(r["lines"], key=lambda x: x["conf"], reverse=True)[:8]
        print("\n[TOP_LINES]")
        for x in top:
            print(f"  - conf={x['conf']:.3f} psm={x['psm']} col={x['col']} bbox={x['bbox']} :: {x['text'][:80]}")

        results.append({"image": str(p), "result": r})

    out_json = OUT_DIR / "debug_phase01_ocr_blockline_v1_results.json"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to: {out_json}")
    print(f"[DEBUG] Debug folder: {debug_dir}")

if __name__ == "__main__":
    main()

# main_debug_phase01_ocr_gridkill_v1.py
from __future__ import annotations
import json
from pathlib import Path

from ocr_engine_gridkill_v1 import run_ocr


def main():
    ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]  # D:\V10_SYSTEM
    SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
    OUT_DIR = Path(__file__).resolve().parent / "output"
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"[DEBUG] ROOT_V10_SYSTEM = {ROOT_V10_SYSTEM}")
    print(f"[DEBUG] SAMPLE_DIR = {SAMPLE_DIR} exists={SAMPLE_DIR.exists()}")
    print(f"[DEBUG] OUT_DIR = {OUT_DIR}")

    imgs = [SAMPLE_DIR / f"IMG_{i:03d}.jpg" for i in [14, 15, 16]]
    results = {}

    for p in imgs:
        print(f"\n=== RUN: {p} ===")
        dbg = OUT_DIR / "debug_gridkill_v1" / p.stem
        r = run_ocr(str(p), debug_dir=str(dbg))

        print("OCR_ENGINE:", r.get("engine"))
        print("OCR_CONF:", round(float(r.get("confidence", 0.0)), 3))
        print("OCR_SYMBOLS_OK:", r.get("symbols_ok"))
        print("LINES_TOTAL:", r.get("lines_total"), "LINES_USED:", r.get("lines_used"))
        preview = (r.get("text") or "")[:220].replace("\n", "\\n")
        print("TEXT_PREVIEW:", preview)

        # show top 5 lines by conf
        lines = r.get("lines") or []
        lines_sorted = sorted(lines, key=lambda x: x.get("conf", 0.0), reverse=True)[:5]
        print("\n[TOP_LINES]")
        for x in lines_sorted:
            print(f"  - conf={x['conf']:.3f} y={x['y0']}-{x['y1']} ink={x['ink_ratio']:.3f} math={x['math']} :: {x['text'][:80]}")

        results[p.name] = r

    out_json = OUT_DIR / "debug_phase01_ocr_gridkill_v1_results.json"
    out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Saved results to: {out_json}")
    print(f"[DEBUG] Debug images folder: {OUT_DIR / 'debug_gridkill_v1'}")


if __name__ == "__main__":
    main()

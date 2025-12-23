"""
main_debug_kmd_v6.py — batch runner for KMD v6

Run:
    python main_debug_kmd_v6.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output"
"""

from __future__ import annotations
import os, glob, argparse
from engine_kmd_v6 import process_image, write_json

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", default=r"D:\V10_SYSTEM\sample_images")
    ap.add_argument("--pattern", default="IMG_*.jpg")
    ap.add_argument("--out_dir", default=r"D:\V10_SYSTEM\PHASE01_V6_1\output")
    ap.add_argument("--max_rois", type=int, default=3)
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    paths = sorted(glob.glob(os.path.join(args.in_dir, args.pattern)))
    if not paths:
        raise SystemExit(f"No images found in {args.in_dir} pattern={args.pattern}")

    results = []
    for p in paths:
        try:
            r = process_image(p, out_dir=args.out_dir, max_rois=args.max_rois)
            print(os.path.basename(p), "=>", r.get("decision"), "conf=", round(r.get("ocr_conf", 0.0), 3),
                  "grid_raw=", round(r.get("grid_ratio_raw", 0.0), 3),
                  "grid_norm=", round(r.get("grid_ratio_norm", 0.0), 3))
        except Exception as e:
            r = {"image_name": os.path.basename(p), "error": repr(e), "decision": "ERROR"}
            print(os.path.basename(p), "=> ERROR", repr(e))
        results.append(r)

    counts = {}
    for r in results:
        d = r.get("decision", "?")
        counts[d] = counts.get(d, 0) + 1

    payload = {
        "images_total": len(paths),
        "best_by_image": {r.get("image_name", str(i)): r for i, r in enumerate(results)},
        "counts": counts,
    }

    out_json = os.path.join(args.out_dir, "kmd_v6_summary.json")
    write_json(out_json, payload)

    print("Done. counts=", counts)
    print("Wrote:", out_json)
    print("Debug images in:", os.path.join(args.out_dir, "debug_images"))

if __name__ == "__main__":
    main()

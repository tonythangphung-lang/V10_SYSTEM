# main_debug_kmd_v9.py — batch runner for KMD v9 (no backslash warnings in docstring)

from __future__ import annotations
import os, glob, argparse
from engine_kmd_v9 import process_image, write_json

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", default=r"D:\V10_SYSTEM\sample_images")
    ap.add_argument("--pattern", default="IMG_*.jpg")
    ap.add_argument("--out_dir", default=r"D:\V10_SYSTEM\PHASE01_V6_1\output")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    paths = sorted(glob.glob(os.path.join(args.in_dir, args.pattern)))
    if not paths:
        raise SystemExit(f"No images found in {args.in_dir} pattern={args.pattern}")

    results = []
    for p in paths:
        try:
            r = process_image(p, out_dir=args.out_dir)
        except Exception as e:
            r = {"image_name": os.path.basename(p), "error": repr(e), "decision": "ERROR"}
        results.append(r)
        print(f"{r.get('image_name')} => {r.get('decision')} conf={r.get('ocr_conf',0):.3f} grid_raw={r.get('grid_ratio_raw',0):.3f} br={r.get('branch')}")

    counts = {}
    for r in results:
        d = r.get("decision","?")
        counts[d] = counts.get(d,0) + 1

    payload = {
        "version": "KMD_v9",
        "images_total": len(paths),
        "counts": counts,
        "best_by_image": {r.get("image_name", str(i)): r for i,r in enumerate(results)},
    }

    out_json = os.path.join(args.out_dir, "kmd_v9_summary.json")
    write_json(out_json, payload)

    print("Done. counts=", counts)
    print("Wrote:", out_json)
    print("Debug images in:", os.path.join(args.out_dir, "debug_images"))

if __name__ == "__main__":
    main()

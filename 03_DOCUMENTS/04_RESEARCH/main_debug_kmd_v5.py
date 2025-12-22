# main_debug_kmd_v5.py
import os, glob, argparse
from engine_kmd_v5 import process_image, write_json

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", required=True, help=r'Example: D:\V10_SYSTEM\sample_images')
    ap.add_argument("--out_dir", required=True, help=r'Example: D:\V10_SYSTEM\PHASE01_V6_1\output')
    ap.add_argument("--pattern", default="IMG_*.jpg", help="default IMG_*.jpg")
    ap.add_argument("--force_branch", default="AUTO", choices=["AUTO","A2","B","C"])
    args = ap.parse_args()

    in_dir = args.in_dir
    out_dir = args.out_dir
    os.makedirs(out_dir, exist_ok=True)

    paths = sorted(glob.glob(os.path.join(in_dir, args.pattern)))
    if not paths:
        print("No images found:", os.path.join(in_dir, args.pattern))
        return

    results = []
    counts = {}
    for p in paths:
        r = process_image(p, out_dir=out_dir, force_branch=args.force_branch, debug=True)
        results.append(r)
        counts[r.get("decision","RECAPTURE")] = counts.get(r.get("decision","RECAPTURE"), 0) + 1
        print(os.path.basename(p), "=>", r.get("decision"), "conf=", round(r.get("ocr_conf",0.0),3), "grid=", round(r.get("grid_ratio",0.0),3))

    summary = {
        "images_total": len(results),
        "counts": counts,
        "best_by_image": {r["image_name"]: r for r in results},
    }
    out_json = os.path.join(out_dir, "kmd_v5_summary.json")
    write_json(out_json, summary)
    print("Done. counts=", counts)
    print("Wrote:", out_json)
    print("Debug images in:", os.path.join(out_dir, "debug_images"))

if __name__ == "__main__":
    main()

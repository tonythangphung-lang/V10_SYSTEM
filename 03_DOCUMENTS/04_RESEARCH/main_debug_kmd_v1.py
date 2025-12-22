# main_debug_kmd_v1.py
# Run: python main_debug_kmd_v1.py --img_dir "D:\V10_SYSTEM\sample_images" --out_dir ".\output"
from __future__ import annotations
import os
import glob
import json
import argparse
from typing import List, Dict, Any

from engine_kmd_v1 import process_image, save_result_json


def list_images(img_dir: str) -> List[str]:
    exts = ("*.jpg", "*.jpeg", "*.png", "*.bmp", "*.webp")
    paths = []
    for e in exts:
        paths.extend(glob.glob(os.path.join(img_dir, e)))
    # Prefer IMG_001..IMG_016 order if named like that
    def key(p: str) -> Any:
        base = os.path.basename(p)
        # Extract number
        import re
        m = re.search(r"(\d{1,4})", base)
        return (0, int(m.group(1))) if m else (1, base)
    paths = sorted(paths, key=key)
    return paths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--img_dir", required=True, help="Folder containing IMG_001..IMG_016.jpg")
    ap.add_argument("--out_dir", required=True, help="Output folder (will create output/*.json + debug_images)")
    ap.add_argument("--branch", default="AUTO", choices=["A", "B", "C", "AUTO"], help="Gridkill branch")
    ap.add_argument("--limit", type=int, default=0, help="Limit number of images (0=all)")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    img_paths = list_images(args.img_dir)
    if args.limit and args.limit > 0:
        img_paths = img_paths[: args.limit]

    if len(img_paths) == 0:
        raise SystemExit(f"No images found in: {args.img_dir}")

    branches = ["A", "B", "C"] if args.branch == "AUTO" else [args.branch]

    all_results: List[Dict[str, Any]] = []
    best_by_image: Dict[str, Dict[str, Any]] = {}

    for img_path in img_paths:
        name = os.path.basename(img_path)
        best = None

        for br in branches:
            res = process_image(img_path, out_dir=args.out_dir, branch=br, save_debug=True)
            save_result_json(res, args.out_dir)
            d = res.__dict__
            all_results.append(d)

            # Pick best per image by decision then by math_score
            rank = {"PASS_PHASE1": 3, "OLY_DENSE_ROUTE_4V10": 2, "RECAPTURE": 1}
            if best is None:
                best = d
            else:
                if rank[d["decision"]] > rank[best["decision"]]:
                    best = d
                elif rank[d["decision"]] == rank[best["decision"]] and d["math_score"] > best["math_score"]:
                    best = d

        best_by_image[name] = best

    # Summary
    summary = {
        "images_total": len(img_paths),
        "runs_total": len(all_results),
        "best_by_image": best_by_image,
        "counts": {
            "PASS_PHASE1": sum(1 for k, v in best_by_image.items() if v["decision"] == "PASS_PHASE1"),
            "OLY_DENSE_ROUTE_4V10": sum(1 for k, v in best_by_image.items() if v["decision"] == "OLY_DENSE_ROUTE_4V10"),
            "RECAPTURE": sum(1 for k, v in best_by_image.items() if v["decision"] == "RECAPTURE"),
        }
    }

    with open(os.path.join(args.out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print("=== KMD SUMMARY ===")
    print(json.dumps(summary["counts"], ensure_ascii=False, indent=2))
    print(f"summary.json -> {os.path.abspath(os.path.join(args.out_dir, 'summary.json'))}")


if __name__ == "__main__":
    main()

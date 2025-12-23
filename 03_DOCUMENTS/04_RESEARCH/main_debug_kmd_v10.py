# main_debug_kmd_v10.py
# Batch run IMG_001..IMG_016.jpg
# Usage (PowerShell):
#   python main_debug_kmd_v10.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output"

import os
import glob
import argparse
from collections import Counter

from engine_kmd_v10 import process_image, write_json, calibrate_grid_norm, _grid_raw_score
import cv2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", type=str, default=r"D:\V10_SYSTEM\sample_images")
    ap.add_argument("--out_dir", type=str, default=r"D:\V10_SYSTEM\PHASE01_V6_1\output")
    args = ap.parse_args()

    in_dir = args.in_dir
    out_dir = args.out_dir
    debug_dir = os.path.join(out_dir, "debug_images_v10")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(debug_dir, exist_ok=True)

    imgs = sorted(glob.glob(os.path.join(in_dir, "IMG_*.jpg")))
    if not imgs:
        print("No images found:", in_dir)
        return

    # 1) Calibration pass
    grid_raws = []
    for p in imgs:
        im = cv2.imread(p)
        if im is None:
            grid_raws.append(0.0)
            continue
        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        grid_raws.append(float(_grid_raw_score(gray)))

    calib = calibrate_grid_norm(grid_raws)
    print("Calibration:", calib)

    # 2) Run
    best_by_image = {}
    counts = Counter()

    for p in imgs:
        base = os.path.basename(p)
        best = process_image(
            img_path=p,
            out_debug_dir=debug_dir,
            calib=calib,
            max_rois=3,
            dense_thr=0.75,
            save_all_branch_debug=True,
        )
        best_by_image[base] = best
        counts[best.get("decision", "UNKNOWN")] += 1

        print(f"{base} => {best.get('decision')} conf={best.get('ocr_conf')} grid_raw={best.get('grid_raw')} grid_norm={best.get('grid_norm')} br={best.get('branch')} roi={best.get('roi_index')}")

    summary = {
        "version": "KMD_v10",
        "calibration": calib,
        "counts": dict(counts),
        "best_by_image": best_by_image,
    }

    out_json = os.path.join(out_dir, "kmd_v10_summary.json")
    write_json(out_json, summary)
    print("Done. counts=", dict(counts))
    print("Wrote:", out_json)
    print("Debug images in:", debug_dir)


if __name__ == "__main__":
    main()

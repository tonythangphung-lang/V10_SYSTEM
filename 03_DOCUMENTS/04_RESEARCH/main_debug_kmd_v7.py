# main_debug_kmd_v7.py
from __future__ import annotations

import os
import glob
import argparse
import numpy as np

from engine_kmd_v7 import process_image, write_json, grid_raw_only, Calib


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--in_dir", type=str, default=r"D:\V10_SYSTEM\sample_images")
    p.add_argument("--out_dir", type=str, default=r"D:\V10_SYSTEM\PHASE01_V6_1\output")
    return p.parse_args()


def main():
    args = parse_args()
    in_dir = args.in_dir
    out_dir = args.out_dir

    img_paths = sorted(glob.glob(os.path.join(in_dir, "IMG_*.jpg")))
    if not img_paths:
        img_paths = sorted(glob.glob(os.path.join(in_dir, "*.jpg")))

    debug_dir = os.path.join(out_dir, "debug_images")
    os.makedirs(debug_dir, exist_ok=True)

    # PASS 0: calibration
    raws = []
    for pth in img_paths:
        try:
            r = grid_raw_only(pth)
            raws.append(r)
        except Exception:
            raws.append(0.0)

    raws_np = np.array(raws, dtype=np.float32)
    p25 = float(np.percentile(raws_np, 25))
    p90 = float(np.percentile(raws_np, 90))
    calib = Calib(grid_p25=p25, grid_p90=p90)

    print("Calibration:", {"grid_p25": p25, "grid_p90": p90})

    # PASS 1: process all
    best_by_image = {}
    counts = {}

    for pth in img_paths:
        best = process_image(
            pth,
            out_debug_dir=debug_dir,
            calib=calib,
            pass_soft=0.15,
            pass_hard=0.22,
            dense_norm=0.78,
        )
        best_by_image[best["image_name"]] = best
        d = best.get("decision", "RECAPTURE")
        counts[d] = counts.get(d, 0) + 1

        print(
            f'{best["image_name"]} => {d} '
            f'conf={best.get("ocr_conf",0):.3f} '
            f'grid_raw={best.get("grid_ratio_raw",0):.3f} '
            f'grid_norm={best.get("grid_ratio_norm",0):.3f} '
            f'per={best.get("grid_periodicity",0):.3f}'
        )

    summary = {
        "version": "KMD_v7",
        "calibration": {"grid_p25": p25, "grid_p90": p90},
        "counts": counts,
        "best_by_image": best_by_image,
    }

    out_json = os.path.join(out_dir, "kmd_v7_summary.json")
    write_json(out_json, summary)

    print("Done. counts=", counts)
    print("Wrote:", out_json)
    print("Debug images in:", debug_dir)


if __name__ == "__main__":
    main()

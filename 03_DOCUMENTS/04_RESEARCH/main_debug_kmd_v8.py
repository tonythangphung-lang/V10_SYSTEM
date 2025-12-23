# main_debug_kmd_v8.py
# Batch 1..16, auto-calibrate grid_p25/p90, write summary json

from __future__ import annotations
import os, glob, argparse
from typing import Dict, Any, List
import numpy as np
import cv2

from engine_kmd_v8 import process_image, write_json, Calib, _grid_ratio_raw, _to_gray

def calibrate(in_paths: List[str]) -> Calib:
    raws = []
    for p in in_paths:
        bgr = cv2.imread(p, cv2.IMREAD_COLOR)
        if bgr is None:
            continue
        gray = _to_gray(bgr)
        raws.append(_grid_ratio_raw(gray))
    if not raws:
        return Calib()
    p25 = float(np.percentile(raws, 25))
    p90 = float(np.percentile(raws, 90))
    return Calib(grid_p25=p25, grid_p90=p90)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", required=True)
    ap.add_argument("--out_dir", required=True)
    args = ap.parse_args()

    in_paths = sorted(glob.glob(os.path.join(args.in_dir, "IMG_*.jpg")))
    os.makedirs(args.out_dir, exist_ok=True)

    calib = calibrate(in_paths)
    print(f"Calibration: {{'grid_p25': {calib.grid_p25}, 'grid_p90': {calib.grid_p90}}}")

    best_by_image: Dict[str, Any] = {}
    counts: Dict[str, int] = {}

    for p in in_paths:
        res = process_image(p, args.out_dir, calib, debug=True)
        base = os.path.basename(p)
        best_by_image[base] = res
        dec = res.get("decision", "ERR")
        counts[dec] = counts.get(dec, 0) + 1

        print(
            f"{base} => {dec} conf={res.get('ocr_conf',0):.3f} "
            f"grid_raw={res.get('grid_ratio_raw',0):.3f} grid_norm={res.get('grid_ratio_norm',0):.3f} "
            f"per={res.get('grid_periodicity',0):.3f} br={res.get('branch','?')}"
        )

    summary = {
        "version": "KMD_v8",
        "calibration": {"grid_p25": calib.grid_p25, "grid_p90": calib.grid_p90},
        "counts": counts,
        "best_by_image": best_by_image
    }

    out_json = os.path.join(args.out_dir, "kmd_v8_summary.json")
    write_json(out_json, summary)
    print("Done. counts=", counts)
    print("Wrote:", out_json)
    print("Debug images in:", os.path.join(args.out_dir, "debug_images"))

if __name__ == "__main__":
    main()

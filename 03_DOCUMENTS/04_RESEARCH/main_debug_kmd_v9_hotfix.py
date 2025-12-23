# main_debug_kmd_v9_hotfix.py
from __future__ import annotations

import os
import glob
import argparse
from collections import Counter

from engine_kmd_v9_hotfix import (
    calibrate_grid_raw, process_image, write_json, ensure_dir, Calibration
)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", default=r"D:\V10_SYSTEM\sample_images")
    ap.add_argument("--out_dir", default=r"D:\V10_SYSTEM\PHASE01_V6_1\output")
    args = ap.parse_args()

    in_dir = args.in_dir
    out_dir = args.out_dir
    ensure_dir(out_dir)

    img_paths = sorted(glob.glob(os.path.join(in_dir, "IMG_*.jpg")))
    if not img_paths:
        raise SystemExit(f"No IMG_*.jpg in {in_dir}")

    # calibration from full images (fast)
    cal = calibrate_grid_raw(img_paths)
    print("Calibration:", {"grid_p25": cal.p25, "grid_p90": cal.p90})

    debug_dir = os.path.join(out_dir, "debug_images")
    ensure_dir(debug_dir)

    results = []
    counts = Counter()

    for p in img_paths:
        r = process_image(p, debug_dir, cal, max_rois=3)
        results.append(r)
        counts[r["decision"]] += 1

        base = os.path.basename(p)
        print(f"{base} => {r['decision']} conf={r['ocr_conf']:.3f} grid_raw={r['grid_raw']:.3f} grid_norm={r['grid_norm']:.3f} per={r['per']:.3f} br={r.get('branch')} roi={r.get('roi_id')}")

        # If ERROR: print first line of traceback to screen (thầy nhìn ngay)
        if r["decision"] == "ERROR":
            err = r.get("error", "")
            print("  ERROR:", err)
            tb = (r.get("traceback", "") or "").splitlines()
            if tb:
                print("  TRACE:", tb[-1])

    out_summary = os.path.join(out_dir, "kmd_v9_hotfix_summary.json")
    payload = {
        "calibration": {"grid_p25": cal.p25, "grid_p90": cal.p90},
        "counts": dict(counts),
        "best_by_image": {r["image"]: r for r in results},
    }
    write_json(out_summary, payload)
    print("Done. counts=", dict(counts))
    print("Wrote:", out_summary)
    print("Debug images in:", debug_dir)

if __name__ == "__main__":
    main()

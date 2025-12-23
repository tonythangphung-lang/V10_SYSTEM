# main_debug_ab_analyzer_v1.py
# Usage:
#   python main_debug_ab_analyzer_v1.py --a IMG_017.jpg --b IMG_018.jpg --out_dir output/ab_debug
import argparse
from pathlib import Path
import cv2
import numpy as np
import json

def _clahe(gray):
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)

def _adaptive_bin_inv(gray):
    g = _clahe(gray)
    bw = cv2.adaptiveThreshold(
        g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY,
        35, 10
    )
    return 255 - bw  # white = ink+grid, black = background

def _grid_mask_from_bin_inv(bin_inv):
    h, w = bin_inv.shape[:2]
    k_h = max(20, w // 30)
    k_v = max(20, h // 30)
    horiz = cv2.morphologyEx(
        bin_inv, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1))
    )
    vert = cv2.morphologyEx(
        bin_inv, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v))
    )
    grid = cv2.bitwise_or(horiz, vert)
    return grid, k_h, k_v

def compute_metrics(bgr):
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    bin_inv = _adaptive_bin_inv(gray)

    # glare_ratio: high V, low S (specular highlight)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    H, S, V = cv2.split(hsv)
    glare = (V > 245) & (S < 40)
    glare_ratio = float(glare.mean())

    # sharpness: variance of Laplacian
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    # grid mask
    grid_mask, k_h, k_v = _grid_mask_from_bin_inv(bin_inv)

    ink_ratio = float((bin_inv > 0).mean())
    grid_ratio = float((grid_mask > 0).mean())

    ink_wo_grid = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid_mask))
    ink_after_grid_ratio = float((ink_wo_grid > 0).mean())

    # ink-bg gap (median background - median ink on original gray)
    ink_pixels = gray[bin_inv > 0]
    bg_pixels = gray[bin_inv == 0]
    if ink_pixels.size == 0 or bg_pixels.size == 0:
        ink_bg_gap = 0.0
    else:
        ink_bg_gap = float(np.median(bg_pixels) - np.median(ink_pixels))

    return {
        "ink_bg_gap": ink_bg_gap,
        "grid_ratio": grid_ratio,
        "glare_ratio": glare_ratio,
        "sharpness": sharpness,
        "ink_ratio": ink_ratio,
        "ink_after_grid_ratio": ink_after_grid_ratio,
        "kernels": {"k_h": int(k_h), "k_v": int(k_v)},
        "_debug": {"bin_inv": bin_inv, "grid_mask": grid_mask, "ink_wo_grid": ink_wo_grid, "glare_mask": (glare.astype(np.uint8) * 255)}
    }

def save_debug(out_dir: Path, tag: str, bgr, metrics):
    out_dir.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_dir / f"{tag}_00_rgb.jpg"), bgr)
    cv2.imwrite(str(out_dir / f"{tag}_01_bin_inv.png"), metrics["_debug"]["bin_inv"])
    cv2.imwrite(str(out_dir / f"{tag}_02_grid_mask.png"), metrics["_debug"]["grid_mask"])
    cv2.imwrite(str(out_dir / f"{tag}_03_ink_wo_grid.png"), metrics["_debug"]["ink_wo_grid"])
    cv2.imwrite(str(out_dir / f"{tag}_04_glare_mask.png"), metrics["_debug"]["glare_mask"])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True, help="no-flash image path")
    ap.add_argument("--b", required=True, help="flash image path")
    ap.add_argument("--out_dir", default="", help="optional debug output folder")
    args = ap.parse_args()

    a_path = Path(args.a)
    b_path = Path(args.b)

    a = cv2.imread(str(a_path))
    b = cv2.imread(str(b_path))
    if a is None:
        raise FileNotFoundError(f"Cannot read: {a_path}")
    if b is None:
        raise FileNotFoundError(f"Cannot read: {b_path}")

    ma = compute_metrics(a)
    mb = compute_metrics(b)

    # strip debug arrays before json
    ja = {k: v for k, v in ma.items() if k != "_debug"}
    jb = {k: v for k, v in mb.items() if k != "_debug"}

    diff = {}
    for k in ["ink_bg_gap","grid_ratio","glare_ratio","sharpness","ink_ratio","ink_after_grid_ratio"]:
        diff[k] = float(jb[k] - ja[k])

    report = {
        "A_no_flash": {"file": str(a_path), **ja},
        "B_flash": {"file": str(b_path), **jb},
        "B_minus_A": diff
    }

    print("=== A/B ANALYZER ===")
    for side, obj in [("A_no_flash", report["A_no_flash"]), ("B_flash", report["B_flash"])]:
        print(f"\n[{side}] {Path(obj['file']).name}")
        print(f"  ink_bg_gap           : {obj['ink_bg_gap']:.1f}")
        print(f"  grid_ratio           : {obj['grid_ratio']:.4f}")
        print(f"  glare_ratio          : {obj['glare_ratio']:.6f}")
        print(f"  sharpness            : {obj['sharpness']:.1f}")
        print(f"  ink_ratio            : {obj['ink_ratio']:.4f}")
        print(f"  ink_after_grid_ratio : {obj['ink_after_grid_ratio']:.4f}")
        print(f"  kernels              : {obj['kernels']}")

    print("\n[B - A] (flash - noflash)")
    for k, v in report["B_minus_A"].items():
        print(f"  {k:20s}: {v:+.6f}" if "ratio" in k else f"  {k:20s}: {v:+.2f}")

    # save
    out_dir = Path(args.out_dir) if args.out_dir else None
    if out_dir:
        save_debug(out_dir, "A", a, ma)
        save_debug(out_dir, "B", b, mb)
        out_json = out_dir / "ab_report.json"
        out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n[DONE] wrote: {out_json}")

if __name__ == "__main__":
    main()

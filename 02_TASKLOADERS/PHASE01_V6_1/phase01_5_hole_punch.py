import argparse
import json
import os
from pathlib import Path

import cv2
import numpy as np


def compute_signal_metrics(gray: np.ndarray) -> dict:
    """
    Compute simple metrics used by Signal Gate / AB measurement.
    gray: uint8 grayscale image (H,W)
    """
    # ink mask (dark pixels)
    ink = (gray < 160).astype(np.uint8)

    # grid-ish mask: detect long horizontal/vertical thin lines using morphology
    # These kernels are intentionally mild; we want a signal, not perfect removal.
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 35))

    # emphasize potential grid lines
    ink_u8 = (ink * 255).astype(np.uint8)
    h_lines = cv2.morphologyEx(ink_u8, cv2.MORPH_OPEN, h_kernel)
    v_lines = cv2.morphologyEx(ink_u8, cv2.MORPH_OPEN, v_kernel)
    grid_mask = cv2.bitwise_or(h_lines, v_lines)
    grid_bin = (grid_mask > 0).astype(np.uint8)

    ink_density = float(ink.mean())
    grid_density = float(grid_bin.mean())
    grid_ratio = float(grid_density / (ink_density + 1e-6))

    return {
        "ink_density": ink_density,
        "grid_density": grid_density,
        "grid_ratio": grid_ratio,
    }


def hole_punch_image(
    gray: np.ndarray,
    step: int = 9,
    hole: int = 1,
) -> tuple[np.ndarray, dict, dict]:
    """
    HOLE PUNCH: perforate the image on a regular lattice to break grid connectivity.
    Returns:
      punched_gray: grayscale after punching (uint8)
      hp_metrics: punch-related metrics
      params: parameters used
    NOTE: This is a topology trick. We do NOT claim it removes grid perfectly.
    """
    H, W = gray.shape[:2]
    punched = gray.copy()

    # punch holes: set small black dots (0) at lattice points
    # Why black? Many pipelines invert; but for connectivity break we want hard discontinuities.
    for y in range(step // 2, H, step):
        for x in range(step // 2, W, step):
            cv2.circle(punched, (x, y), hole, 0, thickness=-1)

    # punched density = fraction of pixels that changed significantly
    changed = (np.abs(punched.astype(np.int16) - gray.astype(np.int16)) > 30).astype(np.uint8)
    punched_density = float(changed.mean())

    hp_metrics = {
        "punched_density": punched_density,
    }
    params = {"step": int(step), "hole": int(hole)}
    return punched, hp_metrics, params


def write_debug_bundle(out_dir: Path, bundle: dict) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    # images
    for k, img in bundle.get("images", {}).items():
        cv2.imwrite(str(out_dir / f"{k}.png"), img)
    # json
    (out_dir / "metrics.json").write_text(json.dumps(bundle.get("metrics", {}), ensure_ascii=False, indent=2), encoding="utf-8")


def process_one(image_path: str, out_dir: str, step: int = 9, hole: int = 1) -> dict:
    p = Path(image_path)
    if not p.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    outp = Path(out_dir)
    outp.mkdir(parents=True, exist_ok=True)

    bgr = cv2.imread(str(p), cv2.IMREAD_COLOR)
    if bgr is None:
        raise RuntimeError(f"Failed to read image: {image_path}")
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)

    before = compute_signal_metrics(gray)

    punched_gray, hp_metrics, params = hole_punch_image(gray, step=step, hole=hole)
    after = compute_signal_metrics(punched_gray)

    bundle = {
        "images": {
            "01_gray": gray,
            "02_punched_gray": punched_gray,
        },
        "metrics": {
            "before": before,
            "after": after,
            "hole_punch": hp_metrics,
            "params": params,
        },
    }
    write_debug_bundle(outp, bundle)

    # return a compact summary for console
    summary = {
        **after,
        **hp_metrics,
        "params": params,
    }
    return summary


def main():
    parser = argparse.ArgumentParser(description="Phase01.5 Hole Punch debug runner")
    parser.add_argument("--image", required=True, help="Path to input image")
    parser.add_argument("--out", required=True, help="Output folder for debug bundle")
    parser.add_argument("--step", type=int, default=9, help="Perforation grid step (odd recommended)")
    parser.add_argument("--hole", type=int, default=1, help="Hole radius (1-3)")
    args = parser.parse_args()

    summary = process_one(args.image, args.out, step=args.step, hole=args.hole)
    print("[OK] wrote debug bundle to:", args.out)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

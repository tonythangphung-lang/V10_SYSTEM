# phase01_ab_measurement.py
"""
Phase01 A/B Measurement
So sánh trước-sau Hole Punch bằng metrics (không dựa vào cảm giác nhìn ảnh).

Usage:
  python phase01_ab_measurement.py --image ..\..\sample_images\IMG_015.jpg --out .\_debug\ab_IMG_015.json
"""

from __future__ import annotations

import argparse
import json
from typing import Dict, Any

import cv2
import numpy as np

from phase01_5_hole_punch import hole_punch_image


def _density(mask_255: np.ndarray) -> float:
    return float(np.count_nonzero(mask_255 > 0) / mask_255.size)


def _grid_mask_from_bin(bin_inv: np.ndarray) -> np.ndarray:
    # copy lại logic grid-mask để A/B nhất quán
    h, w = bin_inv.shape[:2]
    k_h = max(25, w // 30)
    k_v = max(25, h // 30)

    horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1))
    vert_kernel  = cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v))

    horiz = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, horiz_kernel, iterations=1)
    vert  = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, vert_kernel, iterations=1)
    grid = cv2.bitwise_or(horiz, vert)
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid


def compute_basic_metrics_from_bin(bin_inv: np.ndarray) -> Dict[str, Any]:
    grid_mask = _grid_mask_from_bin(bin_inv)
    ink_density = _density(bin_inv)
    grid_density = _density(grid_mask)
    grid_ratio = grid_density / max(ink_density, 1e-6)
    return {
        "ink_density": ink_density,
        "grid_density": grid_density,
        "grid_ratio": grid_ratio,
    }


def run_ab(image_path: str, punch_step: int = 9, hole: int = 1) -> Dict[str, Any]:
    r = hole_punch_image(image_path, step=punch_step, hole=hole)

    A = compute_basic_metrics_from_bin(r.bin_inv)
    B = compute_basic_metrics_from_bin(r.punched)

    # delta
    delta = {
        "grid_ratio_drop": A["grid_ratio"] - B["grid_ratio"],
        "grid_ratio_drop_pct": (A["grid_ratio"] - B["grid_ratio"]) / max(A["grid_ratio"], 1e-6),
        "ink_density_change": B["ink_density"] - A["ink_density"],
    }

    decision = "NO_IMPROVEMENT"
    # rule đơn giản: grid_ratio giảm >= 25% và ink không sụt quá mạnh
    if delta["grid_ratio_drop_pct"] >= 0.25 and delta["ink_density_change"] > -0.08:
        decision = "IMPROVED_FOR_OCR"

    return {
        "image_path": image_path,
        "params": {"punch_step": punch_step, "hole": hole},
        "A_before": A,
        "B_after": B,
        "delta": delta,
        "decision": decision,
        "note": "Nếu decision=IMPROVED_FOR_OCR => thử OCR trên ảnh punched (ROI/block).",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--step", type=int, default=9)
    ap.add_argument("--hole", type=int, default=1)
    args = ap.parse_args()

    result = run_ab(args.image, punch_step=args.step, hole=args.hole)

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"[OK] wrote AB metrics to: {args.out}")


if __name__ == "__main__":
    main()

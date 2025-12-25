# phase01_5_hole_punch.py
"""
Phase01.5 – Hole Punch Engine (skeleton, runnable)

Mục tiêu:
- Đục lỗ topology để "đứt liên thông grid" mà vẫn giữ chữ.
- Xuất debug bundle + metrics JSON để đo A/B.

CHÚ Ý:
- Đây là skeleton thực chiến: ưu tiên đo lường, không cần đẹp.
- Không phụ thuộc PIL/numpy ngoài opencv + numpy.
"""

from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass
from typing import Dict, Any, Tuple

import cv2
import numpy as np


@dataclass
class HolePunchResult:
    # Ảnh nhị phân/gray/clean tuỳ pipeline
    gray: np.ndarray
    bin_inv: np.ndarray
    grid_mask: np.ndarray
    punched: np.ndarray  # ảnh sau khi phá grid (nhị phân hoặc gray)
    metrics: Dict[str, Any]


def _ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def _to_gray(img_bgr: np.ndarray) -> np.ndarray:
    if len(img_bgr.shape) == 2:
        return img_bgr
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)


def _binarize_inv(gray: np.ndarray) -> np.ndarray:
    # adaptive để chịu sáng không đều
    bin_ = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        31,  # block size
        7    # C
    )
    return bin_


def _grid_mask_from_bin(bin_inv: np.ndarray) -> np.ndarray:
    """
    Tách grid bằng morphology line kernels:
    - horizontal lines
    - vertical lines
    """
    h, w = bin_inv.shape[:2]
    # kernel dài theo kích thước ảnh (tune nhẹ)
    k_h = max(25, w // 30)
    k_v = max(25, h // 30)

    horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1))
    vert_kernel  = cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v))

    horiz = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, horiz_kernel, iterations=1)
    vert  = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, vert_kernel, iterations=1)

    grid = cv2.bitwise_or(horiz, vert)
    # dãn nhẹ để ăn đủ nét grid
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid


def _perforate_grid(grid_mask: np.ndarray, step: int = 9, hole: int = 1) -> np.ndarray:
    """
    "Đục lỗ" đều trên grid: tạo pattern chấm đen nhỏ theo lưới step.
    Ý tưởng: phá liên thông của đường dài.
    """
    h, w = grid_mask.shape[:2]
    punch = np.zeros_like(grid_mask)

    # tạo các "lỗ" (điểm 255) theo step
    for y in range(step // 2, h, step):
        for x in range(step // 2, w, step):
            cv2.circle(punch, (x, y), hole, 255, -1)

    # chỉ đục ở nơi có grid
    punched_holes = cv2.bitwise_and(punch, grid_mask)
    # "khoét" grid: grid - holes
    grid_cut = cv2.bitwise_and(grid_mask, cv2.bitwise_not(punched_holes))
    return grid_cut


def _apply_punch(bin_inv: np.ndarray, grid_cut: np.ndarray) -> np.ndarray:
    """
    Loại grid khỏi bin_inv: (ink+grid) - grid
    """
    # ink_only = bin_inv AND NOT(grid_cut)
    ink_only = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid_cut))
    return ink_only


def _density(mask_255: np.ndarray) -> float:
    return float(np.count_nonzero(mask_255 > 0) / mask_255.size)


def hole_punch_image(
    image_path: str,
    step: int = 9,
    hole: int = 1,
) -> HolePunchResult:
    """
    API để module khác import.
    Trả về bundle + metrics để AB đo.
    """
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Cannot read image: {image_path}")

    gray = _to_gray(img)
    bin_inv = _binarize_inv(gray)

    grid_mask = _grid_mask_from_bin(bin_inv)
    grid_cut  = _perforate_grid(grid_mask, step=step, hole=hole)
    punched   = _apply_punch(bin_inv, grid_cut)

    # metrics A/B
    ink_density = _density(bin_inv)
    grid_density = _density(grid_mask)
    punched_density = _density(punched)

    # grid_ratio kiểu "grid / ink" (tránh chia 0)
    grid_ratio = grid_density / max(ink_density, 1e-6)

    metrics = {
        "ink_density": ink_density,
        "grid_density": grid_density,
        "grid_ratio": grid_ratio,
        "punched_density": punched_density,
        "params": {"step": step, "hole": hole},
    }

    return HolePunchResult(
        gray=gray,
        bin_inv=bin_inv,
        grid_mask=grid_mask,
        punched=punched,
        metrics=metrics,
    )


def write_debug_bundle(out_dir: str, r: HolePunchResult) -> None:
    _ensure_dir(out_dir)
    cv2.imwrite(os.path.join(out_dir, "01_gray.png"), r.gray)
    cv2.imwrite(os.path.join(out_dir, "02_bin_inv.png"), r.bin_inv)
    cv2.imwrite(os.path.join(out_dir, "03_grid_mask.png"), r.grid_mask)
    cv2.imwrite(os.path.join(out_dir, "04_punched.png"), r.punched)

    with open(os.path.join(out_dir, "metrics.json"), "w", encoding="utf-8") as f:
        json.dump(r.metrics, f, ensure_ascii=False, indent=2)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True, help="Path to input image")
    ap.add_argument("--out", required=True, help="Output folder for debug bundle")
    ap.add_argument("--step", type=int, default=9, help="Perforation grid step (px)")
    ap.add_argument("--hole", type=int, default=1, help="Hole radius (px)")
    args = ap.parse_args()

    r = hole_punch_image(args.image, step=args.step, hole=args.hole)
    write_debug_bundle(args.out, r)
    print(f"[OK] wrote debug bundle to: {args.out}")
    print(json.dumps(r.metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

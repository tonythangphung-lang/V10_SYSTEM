
"""
Phase01.5 – Hole Punch Engine (Skeleton)

Mục tiêu theo spec:
- Tạo INK_PROTECT_MASK (bảo vệ chữ theo stroke thickness)
- Tạo GRID_MASK (linearity/length + line-extract)
- Remove grid + inpaint
- Xuất debug bundle + metrics.json

Lưu ý:
- Đây là skeleton để Trí Tâm 15D thi công, tập trung topology/morphology, KHÔNG OCR.
"""

from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any, Tuple, Optional

# Phase01.5 cần OpenCV. (Nếu máy chưa có: pip install opencv-python)
import cv2
import numpy as np


@dataclass
class HolePunchResult:
    clean_image: np.ndarray
    metrics: Dict[str, Any]
    debug: Dict[str, np.ndarray]  # name -> image


def _to_gray(img: np.ndarray) -> np.ndarray:
    if len(img.shape) == 2:
        return img
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def _adaptive_threshold(gray: np.ndarray) -> np.ndarray:
    # Binary inverse: chữ (mực) thành 1, nền thành 0
    return cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        31, 7
    )


def _skeletonize(bin_img: np.ndarray) -> np.ndarray:
    # Skeletonization bằng thinning (morphological)
    skel = np.zeros_like(bin_img)
    element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    img = bin_img.copy()
    while True:
        eroded = cv2.erode(img, element)
        temp = cv2.dilate(eroded, element)
        temp = cv2.subtract(img, temp)
        skel = cv2.bitwise_or(skel, temp)
        img = eroded.copy()
        if cv2.countNonZero(img) == 0:
            break
    return skel


def _stroke_thickness_mask(bin_ink: np.ndarray, p: float = 0.65) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Dựng INK_PROTECT_MASK dựa trên thickness map:
    thickness_at_skeleton = 2 * DT(skeleton)
    """
    skel = _skeletonize(bin_ink)
    # Distance transform trên bin_ink (nơi ink=255)
    dt = cv2.distanceTransform((bin_ink > 0).astype(np.uint8), cv2.DIST_L2, 3)
    # thickness chỉ meaningful tại skeleton
    thick_vals = (2.0 * dt)[skel > 0]
    if thick_vals.size == 0:
        return np.zeros_like(bin_ink), {"stroke_p": p, "stroke_thr": None, "stroke_vals": 0}

    thr = float(np.quantile(thick_vals, p))
    thickness_map = 2.0 * dt
    protect = (thickness_map >= thr).astype(np.uint8) * 255
    meta = {
        "stroke_p": p,
        "stroke_thr": thr,
        "stroke_vals": int(thick_vals.size),
        "stroke_mean": float(thick_vals.mean()),
    }
    return protect, meta


def _extract_grid_mask(bin_ink: np.ndarray) -> np.ndarray:
    """
    GRID mask v1:
    - line-extract ngang/dọc bằng kernel dài
    - grid = horiz OR vert
    """
    # kernel dài: tune theo ảnh ô-ly
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 35))

    horiz = cv2.morphologyEx(bin_ink, cv2.MORPH_OPEN, h_kernel, iterations=1)
    vert = cv2.morphologyEx(bin_ink, cv2.MORPH_OPEN, v_kernel, iterations=1)
    grid = cv2.bitwise_or(horiz, vert)
    return grid


def hole_punch_v1(image_path: str, stroke_quantile: float = 0.65) -> HolePunchResult:
    """
    Thực thi Hole Punch v1 theo spec:
    - Gray -> adaptive threshold -> ink_candidate
    - Protect mask by stroke thickness
    - Grid mask by line-extract
    - grid_mask = grid_mask AND NOT protect
    - Remove + inpaint
    """
    bgr = cv2.imread(image_path, cv2.IMREAD_COLOR)
    if bgr is None:
        raise FileNotFoundError(f"Cannot read image: {image_path}")

    gray = _to_gray(bgr)
    ink = _adaptive_threshold(gray)

    # Nối nét chữ nhẹ
    ink = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=1)

    protect, stroke_meta = _stroke_thickness_mask(ink, p=stroke_quantile)
    grid = _extract_grid_mask(ink)

    # Bảo vệ chữ: loại grid trùng protect
    grid_kill = cv2.bitwise_and(grid, cv2.bitwise_not(protect))

    # Remove grid: set pixel grid về background (trắng)
    removed = bgr.copy()
    removed[grid_kill > 0] = (255, 255, 255)

    # Inpaint (nhẹ) để lấp các “sẹo” grid
    inpainted = cv2.inpaint(removed, (grid_kill > 0).astype(np.uint8), 3, cv2.INPAINT_TELEA)

    # Metrics bắt buộc cho routing (theo spec)
    h, w = gray.shape[:2]
    grid_ratio = float(np.count_nonzero(grid) / (h * w))
    ink_ratio = float(np.count_nonzero(ink) / (h * w))
    ink_after_grid_ratio = float(np.count_nonzero(cv2.bitwise_and(ink, cv2.bitwise_not(grid))) / (h * w))

    metrics = {
        "grid_ratio": grid_ratio,
        "ink_ratio": ink_ratio,
        "ink_after_grid_ratio": ink_after_grid_ratio,
        "stroke": stroke_meta,
    }

    debug = {
        "gray": gray,
        "ink_mask": ink,
        "grid_mask": grid,
        "ink_protect_mask": protect,
        "grid_kill_mask": grid_kill,
    }

    return HolePunchResult(clean_image=inpainted, metrics=metrics, debug=debug)


def save_debug_bundle(out_dir: str, result: HolePunchResult) -> None:
    p = Path(out_dir)
    p.mkdir(parents=True, exist_ok=True)

    # Save images
    for name, img in result.debug.items():
        cv2.imwrite(str(p / f"{name}.png"), img)

    cv2.imwrite(str(p / "clean_image.png"), result.clean_image)

    # Save metrics
    import json
    with open(p / "metrics.json", "w", encoding="utf-8") as f:
        json.dump(result.metrics, f, ensure_ascii=False, indent=2)


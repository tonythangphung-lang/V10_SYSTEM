#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Phase01 Signal Gate (Router)
- Mục tiêu: đọc ảnh -> tính metrics -> quyết định route: OCR / HOLE_PUNCH / 4V10 / REJECT
- Lưu ý: file này CHỈ router, không cố “đọc bài”.

Run examples:
  python phase01_signal_gate.py --image ../../sample_images/IMG_015.jpg --out_metrics ./_debug/signal_IMG_015.json
  python phase01_signal_gate.py --metrics_json ./_debug/signal_IMG_015.json
"""

from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass
from typing import Any, Dict, Optional

import cv2
import numpy as np


# -----------------------------
# Config (tune here)
# -----------------------------
@dataclass
class GateConfig:
    # nếu mực quá ít: coi như rỗng / chụp nhầm
    ink_density_min: float = 0.015

    # ngưỡng để coi là “grid nặng”
    grid_density_high: float = 0.045
    grid_ratio_high: float = 0.33

    # nếu grid rất nặng và ink cũng khá: ưu tiên hole punch
    force_hole_punch_when_grid_heavy: bool = True

    # fallback routes
    default_route: str = "OCR"


# -----------------------------
# Core metrics
# -----------------------------
def _ensure_gray(img: np.ndarray) -> np.ndarray:
    if img is None:
        raise ValueError("cv2.imread returned None (image not found / unreadable).")
    if len(img.shape) == 2:
        return img
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def compute_binary_ink(gray: np.ndarray) -> np.ndarray:
    """
    Trả về mask ink (nét chữ + đường kẻ) dạng 0/255.
    Dùng adaptive threshold để chịu được ánh sáng không đều.
    """
    g = cv2.GaussianBlur(gray, (5, 5), 0)
    # ink thường là tối -> đảo (THRESH_BINARY_INV) để ink = 255
    bin_inv = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        35,  # blockSize
        11   # C
    )
    return bin_inv


def compute_grid_mask(bin_inv: np.ndarray) -> np.ndarray:
    """
    Tách grid bằng morphology:
    - horizontal lines: kernel (w, 1)
    - vertical lines:   kernel (1, h)
    Kết quả grid_mask = OR(h_lines, v_lines)
    """
    # ảnh vở ô ly: line khá dài -> dùng kernel tương đối dài
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 35))

    h_lines = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, h_kernel, iterations=1)
    v_lines = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, v_kernel, iterations=1)

    grid_mask = cv2.bitwise_or(h_lines, v_lines)

    # làm dày nhẹ để “ăn” hết các nét grid mảnh
    grid_mask = cv2.dilate(grid_mask, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid_mask


def compute_metrics_from_image(image_path: str) -> Dict[str, float]:
    img = cv2.imread(image_path, cv2.IMREAD_COLOR)
    gray = _ensure_gray(img)

    bin_inv = compute_binary_ink(gray)
    grid_mask = compute_grid_mask(bin_inv)

    # density: ratio pixel 255 trên toàn ảnh
    ink_density = float(np.mean(bin_inv > 0))
    grid_density = float(np.mean(grid_mask > 0))
    grid_ratio = float(grid_density / max(ink_density, 1e-6))

    return {
        "ink_density": round(ink_density, 6),
        "grid_density": round(grid_density, 6),
        "grid_ratio": round(grid_ratio, 6),
    }


# -----------------------------
# Router logic
# -----------------------------
def decide_route(metrics: Dict[str, float], cfg: Optional[GateConfig] = None) -> Dict[str, str]:
    cfg = cfg or GateConfig()

    ink = float(metrics.get("ink_density", 0.0))
    gd = float(metrics.get("grid_density", 0.0))
    gr = float(metrics.get("grid_ratio", 0.0))

    # 1) ảnh rỗng / chụp nhầm
    if ink < cfg.ink_density_min:
        return {"route": "REJECT", "reason": "LOW_INK_DENSITY"}

    # 2) grid nặng -> ưu tiên hole punch (đây là điểm thầy cần)
    if cfg.force_hole_punch_when_grid_heavy:
        if (gd >= cfg.grid_density_high) or (gr >= cfg.grid_ratio_high):
            return {"route": "HOLE_PUNCH", "reason": "GRID_HEAVY_ROUTE_TO_HOLE_PUNCH"}

    # 3) mặc định
    return {"route": cfg.default_route, "reason": "DEFAULT_" + cfg.default_route}


# -----------------------------
# IO helpers
# -----------------------------
def load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path: str, obj: Dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


# -----------------------------
# CLI
# -----------------------------
def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Phase01 Signal Gate (Router) - compute metrics and decide route.")
    p.add_argument("--image", help="Path to input image", default=None)
    p.add_argument("--metrics_json", help="Load metrics json instead of image", default=None)
    p.add_argument("--out_metrics", help="Write computed metrics+route to json", default=None)
    return p


def run(image: Optional[str], metrics_json: Optional[str], out_metrics: Optional[str]) -> Dict[str, Any]:
    if metrics_json:
        payload = load_json(metrics_json)
        # chấp nhận cả format {"metrics": {...}} hoặc {"ink_density":...}
        metrics = payload.get("metrics", payload)
        image_path = payload.get("image_path", None)
    else:
        if not image:
            raise ValueError("Need --image or --metrics_json")
        metrics = compute_metrics_from_image(image)
        image_path = image

    decision = decide_route(metrics)

    out = {
        "image_path": image_path,
        "metrics": metrics,
        "route": decision["route"],
        "reason": decision["reason"],
    }

    if out_metrics:
        write_json(out_metrics, out)

    return out


def main() -> None:
    args = build_arg_parser().parse_args()

    result = run(
        image=args.image,
        metrics_json=args.metrics_json,
        out_metrics=args.out_metrics
    )

    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

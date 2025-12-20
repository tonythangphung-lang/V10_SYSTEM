# ocr_engine_gridkill_v1.py
from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict, Any, List, Tuple, Optional

import cv2
import numpy as np
import pytesseract


def _ensure_dir(p: str) -> None:
    os.makedirs(p, exist_ok=True)


def _save(debug_dir: Optional[str], name: str, img: np.ndarray) -> None:
    if not debug_dir:
        return
    _ensure_dir(debug_dir)
    cv2.imwrite(os.path.join(debug_dir, name), img)


def _clahe_gray(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(gray)


def _to_gray(img_bgr: np.ndarray) -> np.ndarray:
    if len(img_bgr.shape) == 2:
        return img_bgr
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)


def _binarize_inv(gray: np.ndarray) -> np.ndarray:
    # text = white on black (INV) for morphology
    g = _clahe_gray(gray)
    g = cv2.GaussianBlur(g, (3, 3), 0)
    thr = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        35,  # blockSize (odd)
        12   # C
    )
    return thr


def _grid_mask(bin_inv: np.ndarray) -> np.ndarray:
    h, w = bin_inv.shape[:2]

    # kernel length scales with image size
    kx = max(25, w // 25)  # horizontal
    ky = max(25, h // 25)  # vertical

    horiz = cv2.morphologyEx(
        bin_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1)),
        iterations=1
    )
    vert = cv2.morphologyEx(
        bin_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky)),
        iterations=1
    )

    grid = cv2.bitwise_or(horiz, vert)

    # thicken grid a bit for safer inpaint
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid


def _inpaint_remove_grid(gray: np.ndarray, grid_mask: np.ndarray) -> np.ndarray:
    # inpaint on grayscale keeps character strokes better than subtracting masks on binary
    # mask must be 0/255
    mask = (grid_mask > 0).astype(np.uint8) * 255
    # Telea is usually fine
    clean = cv2.inpaint(gray, mask, 3, cv2.INPAINT_TELEA)
    return clean


def _ink_from_clean_gray(clean_gray: np.ndarray) -> np.ndarray:
    # final binary for OCR: black text on white background
    g = _clahe_gray(clean_gray)
    g = cv2.GaussianBlur(g, (3, 3), 0)
    thr = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        35,
        10
    )
    return thr


def _thinning_if_possible(bin_img: np.ndarray) -> np.ndarray:
    # expects black text on white => invert before thinning
    inv = 255 - bin_img
    if hasattr(cv2, "ximgproc") and hasattr(cv2.ximgproc, "thinning"):
        thin = cv2.ximgproc.thinning(inv)
        out = 255 - thin
        return out
    return bin_img


def _horizontal_projection_lines(bin_img: np.ndarray) -> List[Tuple[int, int]]:
    """
    bin_img: white background (255), black text (0)
    Return list of y-ranges [y0,y1) for line crops.
    """
    # ink = 1 where text
    ink = (bin_img < 128).astype(np.uint8)
    proj = ink.sum(axis=1)  # per-row ink count

    h = bin_img.shape[0]
    # adaptive threshold for "this row contains text"
    row_thresh = max(5, int(0.01 * ink.shape[1]))  # 1% width
    is_text = proj > row_thresh

    lines = []
    y = 0
    while y < h:
        if not is_text[y]:
            y += 1
            continue
        y0 = y
        while y < h and is_text[y]:
            y += 1
        y1 = y

        # pad a bit
        pad = 8
        y0p = max(0, y0 - pad)
        y1p = min(h, y1 + pad)

        # filter tiny bands
        if (y1p - y0p) >= 18:
            lines.append((y0p, y1p))

    # merge close bands (in case of broken projection)
    merged = []
    for y0, y1 in lines:
        if not merged:
            merged.append([y0, y1])
        else:
            if y0 - merged[-1][1] <= 8:
                merged[-1][1] = y1
            else:
                merged.append([y0, y1])
    return [(a, b) for a, b in merged]


def _tess_conf_and_text(bin_line: np.ndarray, psm: int = 7) -> Tuple[float, str]:
    # resize for better OCR
    line = cv2.resize(bin_line, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)

    cfg = f"--oem 1 --psm {psm} -l eng"
    data = pytesseract.image_to_data(line, output_type=pytesseract.Output.DICT, config=cfg)

    texts = []
    confs = []
    n = len(data.get("text", []))
    for i in range(n):
        t = (data["text"][i] or "").strip()
        c = data["conf"][i]
        try:
            c = float(c)
        except Exception:
            c = -1.0
        if t:
            texts.append(t)
        if c >= 0:
            confs.append(c)

    text = " ".join(texts).strip()
    conf = (sum(confs) / len(confs) / 100.0) if confs else 0.0
    return conf, text


def _is_mathish(s: str) -> bool:
    if not s:
        return False
    # quick heuristic
    return any(ch in s for ch in ["=", "+", "-", "(", ")", "x", "X"]) or bool(re.search(r"\d", s))


def run_ocr(image_path: str, debug_dir: Optional[str] = None) -> Dict[str, Any]:
    """
    Returns:
      {
        "engine": "...",
        "text": "...",
        "confidence": float(0..1),
        "symbols_ok": bool,
        "lines": [{"y0":..,"y1":..,"conf":..,"text":..,"math":bool}, ...]
      }
    """
    img = cv2.imread(image_path)
    if img is None:
        return {"engine": "gridkill_v1", "text": "", "confidence": 0.0, "symbols_ok": False, "lines": []}

    gray = _to_gray(img)
    _save(debug_dir, "01_gray.png", gray)

    bin_inv = _binarize_inv(gray)
    _save(debug_dir, "02_bin_inv.png", bin_inv)

    gmask = _grid_mask(bin_inv)
    _save(debug_dir, "03_grid_mask.png", gmask)

    clean_gray = _inpaint_remove_grid(gray, gmask)
    _save(debug_dir, "04_clean_gray.png", clean_gray)

    bin_ocr = _ink_from_clean_gray(clean_gray)
    _save(debug_dir, "05_bin_ocr.png", bin_ocr)

    bin_ocr_thin = _thinning_if_possible(bin_ocr)
    _save(debug_dir, "06_bin_ocr_thin.png", bin_ocr_thin)

    # line segmentation on thinned (usually cleaner)
    line_ranges = _horizontal_projection_lines(bin_ocr_thin)

    lines_out = []
    all_text = []
    confs = []

    for idx, (y0, y1) in enumerate(line_ranges):
        roi = bin_ocr_thin[y0:y1, :]
        # skip empty
        ink_ratio = float((roi < 128).mean())
        if ink_ratio < 0.002:
            continue

        conf, text = _tess_conf_and_text(roi, psm=7)
        math = _is_mathish(text)

        _save(debug_dir, f"line_{idx:02d}_{y0}_{y1}.png", roi)

        lines_out.append({"y0": y0, "y1": y1, "conf": conf, "text": text, "math": math, "ink_ratio": ink_ratio})
        if text:
            all_text.append(text)
        if conf > 0:
            confs.append(conf)

    full_text = "\n".join(all_text).strip()
    full_conf = float(sum(confs) / len(confs)) if confs else 0.0

    # crude symbols_ok: if there is at least one mathish line + conf not zero
    symbols_ok = any(x["math"] for x in lines_out) and full_conf > 0.01

    return {
        "engine": "gridkill_v1",
        "text": full_text,
        "confidence": full_conf,
        "symbols_ok": symbols_ok,
        "lines": lines_out,
        "lines_total": len(line_ranges),
        "lines_used": len(lines_out),
    }

# ocr_engine_gridkill_v1_1.py
from __future__ import annotations
import os, re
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


def _to_gray(img_bgr: np.ndarray) -> np.ndarray:
    if len(img_bgr.shape) == 2:
        return img_bgr
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)


def _clahe(gray: np.ndarray) -> np.ndarray:
    clahe = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8))
    return clahe.apply(gray)


def _light_denoise(gray: np.ndarray) -> np.ndarray:
    # nhẹ thôi, tránh "bay nét"
    return cv2.fastNlMeansDenoising(gray, None, 12, 7, 21)


def _binarize_inv_for_grid(gray: np.ndarray) -> np.ndarray:
    # mục tiêu: grid+ink đều ra trắng trên nền đen để morphology bắt grid
    g = _clahe(gray)
    g = _light_denoise(g)
    g = cv2.GaussianBlur(g, (3, 3), 0)

    # CHỐT: blockSize lớn hơn để chịu nền loang (IMG_015/016)
    thr = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        51,  # <-- tăng từ 35 lên 51
        9    # <-- tăng C nhẹ
    )
    return thr


def _grid_mask(bin_inv: np.ndarray) -> np.ndarray:
    h, w = bin_inv.shape[:2]

    # CHỐT: kernel dài hơn để bắt grid dày (IMG_015/016)
    kx = max(55, w // 14)   # ngang
    ky = max(55, h // 14)   # dọc

    horiz = cv2.morphologyEx(
        bin_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (kx, 1)),
        iterations=2
    )
    vert = cv2.morphologyEx(
        bin_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, ky)),
        iterations=2
    )

    grid = cv2.bitwise_or(horiz, vert)

    # dày hơn 1 chút để inpaint "ăn" hết line
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=2)
    # đóng nhẹ để liền mạch
    grid = cv2.morphologyEx(grid, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)
    return grid


def _inpaint_remove_grid(gray: np.ndarray, grid_mask: np.ndarray) -> np.ndarray:
    mask = (grid_mask > 0).astype(np.uint8) * 255
    # CHỐT: radius lớn hơn chút (3 -> 5) để xoá grid triệt hơn trên IMG_015/016
    clean = cv2.inpaint(gray, mask, 5, cv2.INPAINT_TELEA)
    return clean


def _binarize_for_ocr(clean_gray: np.ndarray) -> np.ndarray:
    # output: nền trắng, chữ đen
    g = _clahe(clean_gray)
    g = _light_denoise(g)
    g = cv2.GaussianBlur(g, (3, 3), 0)

    thr = cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        51,  # <-- đồng bộ với bước trên
        7
    )
    return thr


def _thinning_if_possible(bin_img: np.ndarray) -> np.ndarray:
    inv = 255 - bin_img
    if hasattr(cv2, "ximgproc") and hasattr(cv2.ximgproc, "thinning"):
        thin = cv2.ximgproc.thinning(inv)
        return 255 - thin
    return bin_img


def _horizontal_projection_lines(bin_img: np.ndarray) -> List[Tuple[int, int]]:
    ink = (bin_img < 128).astype(np.uint8)
    proj = ink.sum(axis=1)
    h, w = bin_img.shape[:2]

    # CHỐT: row_thresh mềm hơn để IMG_016 (ít chữ) vẫn bắt được dòng
    row_thresh = max(2, int(0.006 * w))  # ~0.6% width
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

        pad = 10
        y0p = max(0, y0 - pad)
        y1p = min(h, y1 + pad)

        if (y1p - y0p) >= 16:
            lines.append((y0p, y1p))

    # merge bands close
    merged = []
    for y0, y1 in lines:
        if not merged:
            merged.append([y0, y1])
        else:
            if y0 - merged[-1][1] <= 10:
                merged[-1][1] = y1
            else:
                merged.append([y0, y1])
    return [(a, b) for a, b in merged]


def _tess_conf_and_text(bin_line: np.ndarray, psm: int) -> Tuple[float, str]:
    """
    ALWAYS returns (conf, text). Never returns None.
    conf is 0.0..1.0
    """
    try:
        line = cv2.resize(bin_line, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_CUBIC)

        # CHỐT: tuyệt đối không dùng dấu nháy trong config để tránh shlex lỗi
        # và không để khoảng trắng trong whitelist
        whitelist = "0123456789()+-=xX.:,THth"
        cfg = (
            f"--oem 1 --psm {psm} -l eng "
            f"-c tessedit_char_whitelist={whitelist} "
            f"-c preserve_interword_spaces=1"
        )

        data = pytesseract.image_to_data(
            line,
            output_type=pytesseract.Output.DICT,
            config=cfg
        )

        texts: List[str] = []
        confs: List[float] = []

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
        return float(conf), text

    except Exception:
        # TUYỆT ĐỐI phải return tuple để tránh NoneType
        return 0.0, ""


def _is_mathish(s: str) -> bool:
    if not s:
        return False
    return any(ch in s for ch in ["=", "+", "-", "(", ")", "x", "X"]) or bool(re.search(r"\d", s))


def run_ocr(image_path: str, debug_dir: Optional[str] = None) -> Dict[str, Any]:
    img = cv2.imread(image_path)
    if img is None:
        return {"engine": "gridkill_v1_1", "text": "", "confidence": 0.0, "symbols_ok": False, "lines": []}

    gray = _to_gray(img)
    _save(debug_dir, "01_gray.png", gray)

    bin_inv = _binarize_inv_for_grid(gray)
    _save(debug_dir, "02_bin_inv.png", bin_inv)

    gmask = _grid_mask(bin_inv)
    _save(debug_dir, "03_grid_mask.png", gmask)

    clean_gray = _inpaint_remove_grid(gray, gmask)
    _save(debug_dir, "04_clean_gray.png", clean_gray)

    bin_ocr = _binarize_for_ocr(clean_gray)
    _save(debug_dir, "05_bin_ocr.png", bin_ocr)

    bin_thin = _thinning_if_possible(bin_ocr)
    _save(debug_dir, "06_bin_ocr_thin.png", bin_thin)

    line_ranges = _horizontal_projection_lines(bin_thin)

    lines_out = []
    all_text = []
    confs = []

    for idx, (y0, y1) in enumerate(line_ranges):
        roi = bin_thin[y0:y1, :]
        ink_ratio = float((roi < 128).mean())
        if ink_ratio < 0.0015:
            continue

        # pass1 psm7, pass2 fallback psm13 (rất hữu dụng cho dòng ngắn như IMG_016)
        conf7, text7 = _tess_conf_and_text(roi, psm=7)
        conf13, text13 = (0.0, "")
        if (conf7 < 0.04) or (not text7):
            conf13, text13 = _tess_conf_and_text(roi, psm=13)

        if conf13 > conf7:
            conf, text = conf13, text13
            psm_used = 13
        else:
            conf, text = conf7, text7
            psm_used = 7

        math = _is_mathish(text)
        _save(debug_dir, f"line_{idx:02d}_{y0}_{y1}_psm{psm_used}.png", roi)

        lines_out.append({"y0": y0, "y1": y1, "conf": conf, "text": text, "math": math, "ink_ratio": ink_ratio, "psm": psm_used})
        if text:
            all_text.append(text)
        if conf > 0:
            confs.append(conf)

    full_text = "\n".join(all_text).strip()
    full_conf = float(sum(confs) / len(confs)) if confs else 0.0
    symbols_ok = any(x["math"] for x in lines_out) and full_conf > 0.01

    return {
        "engine": "gridkill_v1_1",
        "text": full_text,
        "confidence": full_conf,
        "symbols_ok": symbols_ok,
        "lines": lines_out,
        "lines_total": len(line_ranges),
        "lines_used": len(lines_out),
    }

import os
import re
import shutil
from pathlib import Path

import cv2
import numpy as np
import pytesseract


# ---------------------------
# Utils
# ---------------------------

def _ensure_tesseract_cmd():
    # 1) If user already set it elsewhere, keep
    if getattr(pytesseract.pytesseract, "tesseract_cmd", None):
        cmd = pytesseract.pytesseract.tesseract_cmd
        if cmd and os.path.exists(cmd):
            return cmd

    # 2) Find in PATH
    w = shutil.which("tesseract")
    if w:
        pytesseract.pytesseract.tesseract_cmd = w
        return w

    # 3) Common locations (UB Mannheim installer)
    candidates = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            pytesseract.pytesseract.tesseract_cmd = c
            return c

    # If not found, just return empty (caller can still fail with clear error)
    return ""


def _rotate(img, k90: int):
    # k90 in {0,1,2,3} -> rotate 0/90/180/270 clockwise
    if k90 == 0:
        return img
    if k90 == 1:
        return cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    if k90 == 2:
        return cv2.rotate(img, cv2.ROTATE_180)
    if k90 == 3:
        return cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
    return img


def _adaptive_bin_inv(gray):
    # Invert binary: ink/grid = white(255), background = black(0)  (for morphology)
    # blockSize must be odd
    return cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 31, 15
    )


def _remove_grid(bin_inv):
    """
    Remove notebook grid lines using morphology.
    Input: bin_inv (white strokes on black background)
    Output: text_mask (white text on black), grid_mask (white grid on black)
    """
    h, w = bin_inv.shape[:2]

    # kernel sizes: tuneable
    vk = max(25, h // 25)  # vertical line length
    hk = max(25, w // 25)  # horizontal line length

    vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk))
    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1))

    vertical = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, vertical_kernel, iterations=1)
    horizontal = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, horizontal_kernel, iterations=1)

    grid = cv2.bitwise_or(vertical, horizontal)

    # Slight dilation so grid subtraction is stronger but not too destructive
    grid_dil = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    text = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid_dil))

    # connect broken strokes a little
    text = cv2.morphologyEx(text, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    return text, grid_dil


def _line_segments_from_projection(text_mask, min_h=18, gap_merge=10):
    """
    text_mask: white text pixels on black background (uint8 0/255)
    return list of (y0,y1) segments
    """
    h, w = text_mask.shape[:2]
    proj = (text_mask > 0).sum(axis=1).astype(np.float32)

    # smooth
    win = max(9, (h // 200) * 2 + 1)  # odd
    kernel = np.ones(win, dtype=np.float32) / win
    proj_s = np.convolve(proj, kernel, mode="same")

    thr = max(5.0, float(np.mean(proj_s) * 0.6))
    active = proj_s > thr

    segs = []
    y = 0
    while y < h:
        if not active[y]:
            y += 1
            continue
        y0 = y
        while y < h and active[y]:
            y += 1
        y1 = y

        if (y1 - y0) >= min_h:
            segs.append([y0, y1])

    # merge close segments
    merged = []
    for s in segs:
        if not merged:
            merged.append(s)
            continue
        if s[0] - merged[-1][1] <= gap_merge:
            merged[-1][1] = s[1]
        else:
            merged.append(s)

    return [(int(a), int(b)) for a, b in merged]


def _ocr_line_best(gray_line):
    """
    Try psm 7 and 13; pick best by mean confidence from image_to_data.
    Return: (best_conf, best_text, best_psm)
    """
    # enlarge
    gray = gray_line
    h, w = gray.shape[:2]
    scale = 2
    gray = cv2.resize(gray, (w * scale, h * scale), interpolation=cv2.INTER_CUBIC)

    # light denoise + threshold
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    _, th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # We want black text on white background for Tesseract
    # If background is dark, invert
    if np.mean(th) < 127:
        th = cv2.bitwise_not(th)

    # config: NO quotes to avoid "No closing quotation"
    whitelist = "0123456789+-=()xX*/.,"
    base_cfg = f"--oem 1 -c tessedit_char_whitelist={whitelist} -c preserve_interword_spaces=1"

    best = (0.0, "", 7)
    for psm in (7, 13):
        cfg = f"{base_cfg} --psm {psm}"
        data = pytesseract.image_to_data(th, output_type=pytesseract.Output.DICT, config=cfg, lang="eng")

        confs = []
        words = []
        n = len(data.get("text", []))
        for i in range(n):
            t = (data["text"][i] or "").strip()
            c = int(data["conf"][i]) if str(data["conf"][i]).strip().isdigit() else -1
            if c >= 0 and t:
                confs.append(c)
                words.append(t)

        mean_conf = float(np.mean(confs) / 100.0) if confs else 0.0
        text = " ".join(words).strip()

        if mean_conf > best[0]:
            best = (mean_conf, text, psm)

    return best


def _looks_math(s: str) -> bool:
    if not s:
        return False
    # must contain at least digits or () and operator
    has_digit = bool(re.search(r"\d", s))
    has_op = any(ch in s for ch in ["+", "-", "=", "(", ")", "*", "/"])
    return has_digit and has_op


def _count_equations(lines_text):
    # rough: count lines containing '='
    eq = [t for t in lines_text if "=" in t]
    return len(eq)


def _choose_orientation(img_bgr, debug_dir: Path):
    """
    Try 0/90/180/270 and pick orientation that yields the most line segments
    AFTER grid removal.
    """
    best_k = 0
    best_score = -1
    best_pack = None

    for k in (0, 1, 2, 3):
        im = _rotate(img_bgr, k)
        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        bin_inv = _adaptive_bin_inv(gray)
        text_mask, grid = _remove_grid(bin_inv)
        segs = _line_segments_from_projection(text_mask, min_h=18, gap_merge=12)
        score = len(segs)

        # tie-breaker: prefer more "text pixels"
        score2 = int((text_mask > 0).sum() // 1000)
        total = score * 100000 + score2

        if total > best_score:
            best_score = total
            best_k = k
            best_pack = (im, gray, bin_inv, text_mask, grid, segs)

    # save orientation debug
    if best_pack:
        im, gray, bin_inv, text_mask, grid, segs = best_pack
        cv2.imwrite(str(debug_dir / "00_oriented.png"), im)
        cv2.imwrite(str(debug_dir / "01_gray.png"), gray)
        cv2.imwrite(str(debug_dir / "02_bin_inv.png"), bin_inv)
        cv2.imwrite(str(debug_dir / "03_grid.png"), grid)
        cv2.imwrite(str(debug_dir / "04_text_mask.png"), text_mask)

    return best_k, best_pack


# ---------------------------
# Public API
# ---------------------------

def run_ocr(image_path: str, debug_dir: str | None = None):
    _ensure_tesseract_cmd()

    img_path = Path(image_path)
    if not img_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    img = cv2.imread(str(img_path))
    if img is None:
        raise RuntimeError(f"cv2.imread failed: {image_path}")

    debug_p = Path(debug_dir) if debug_dir else None
    if debug_p:
        debug_p.mkdir(parents=True, exist_ok=True)

    # orientation + base preprocess
    kbest, pack = _choose_orientation(img, debug_p or Path("."))
    im, gray, bin_inv, text_mask, grid, segs = pack

    # detect line segments again (pack already has segs)
    lines = []
    lines_debug = []
    H, W = gray.shape[:2]

    # pad and OCR each line
    pad_y = 6
    for idx, (y0, y1) in enumerate(segs):
        yy0 = max(0, y0 - pad_y)
        yy1 = min(H, y1 + pad_y)

        # crop based on text extent in this band to avoid huge empty areas
        band = text_mask[yy0:yy1, :]
        cols = (band > 0).sum(axis=0)
        xs = np.where(cols > 0)[0]
        if xs.size == 0:
            continue
        x0 = max(0, int(xs.min()) - 8)
        x1 = min(W, int(xs.max()) + 8)

        gray_line = gray[yy0:yy1, x0:x1]

        conf, text, psm = _ocr_line_best(gray_line)
        keep = _looks_math(text)

        lines_debug.append({
            "idx": idx,
            "bbox": [x0, yy0, x1, yy1],
            "conf": conf,
            "psm": psm,
            "keep": keep,
            "text": text
        })

        if debug_p:
            out_line = debug_p / f"line_{idx:03d}_y{yy0}-{yy1}_x{x0}-{x1}_psm{psm}_c{conf:.2f}.png"
            cv2.imwrite(str(out_line), gray_line)

        if keep:
            lines.append((conf, text))

    # aggregate
    kept_texts = [t for _, t in sorted(lines, key=lambda x: -x[0])]
    if lines:
        avg_conf = float(np.mean([c for c, _ in lines]))
    else:
        avg_conf = 0.0

    symbols_ok = True if kept_texts else False
    equations_total = _count_equations(kept_texts)

    result = {
        "engine": "tesseract_line_v2",
        "image_path": str(img_path),
        "orientation_k90": kbest,
        "confidence": avg_conf,
        "symbols_ok": symbols_ok,
        "lines_detected": len(segs),
        "lines_kept": len(kept_texts),
        "equations_total": equations_total,
        "text_lines": kept_texts,
        "debug_lines": lines_debug,
    }

    # preview text
    preview = "\n".join(kept_texts[:12])
    result["text_preview"] = preview

    return result

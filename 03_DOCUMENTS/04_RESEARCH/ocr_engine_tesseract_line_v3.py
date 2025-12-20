# ocr_engine_tesseract_line_v3.py
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import cv2
import numpy as np
import pytesseract


# =========================
# Helpers
# =========================

def _ensure_dir(p: str | Path) -> None:
    Path(p).mkdir(parents=True, exist_ok=True)

def _save_dbg(path: str | Path, img: np.ndarray) -> None:
    cv2.imwrite(str(path), img)

def _to_gray(bgr: np.ndarray) -> np.ndarray:
    if len(bgr.shape) == 2:
        return bgr
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)

def _rotate_k90(img: np.ndarray, k: int) -> np.ndarray:
    k = k % 4
    if k == 0:
        return img
    if k == 1:   # 90 CW
        return cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    if k == 2:   # 180
        return cv2.rotate(img, cv2.ROTATE_180)
    # k == 3  # 90 CCW
    return cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

def _tess_line(img: np.ndarray, psm: int = 7) -> tuple[float, str]:
    """
    OCR 1 line. Return (conf_mean, text).
    NOTE: img should be black text on white background.
    """
    cfg = f"--oem 3 --psm {psm} -c preserve_interword_spaces=1"
    # OPTIONAL whitelist (giảm loạn ký tự). Nếu muốn nới ra, thầy có thể comment 2 dòng dưới.
    cfg += " -c tessedit_char_whitelist=0123456789()+=-./,:TH "
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=cfg)

    texts = data.get("text", [])
    confs = data.get("conf", [])

    # confs có thể có -1, loại bỏ
    good = []
    words = []
    for t, c in zip(texts, confs):
        try:
            c = float(c)
        except Exception:
            continue
        t = (t or "").strip()
        if t == "":
            continue
        if c >= 0:
            good.append(c)
        words.append(t)

    text = " ".join(words).strip()
    conf = float(np.mean(good)) / 100.0 if good else 0.0
    return conf, text

def _clean_text(s: str) -> str:
    s = s.replace("—", "-").replace("–", "-")
    s = re.sub(r"\s+", " ", s).strip()
    return s

# Regex “equation-ish” (linh hoạt, vì OCR có thể thiếu ngoặc)
EQ_RE = re.compile(
    r"(-?\d+)\s*[\+\-]\s*(-?\d+)\s*=\s*(-?\d+)"
)

def _looks_like_math_line(text: str) -> bool:
    t = text
    if len(t) < 3:
        return False
    # Có số và có dấu toán cơ bản
    has_digit = any(ch.isdigit() for ch in t)
    has_op = any(ch in "+-=" for ch in t)
    return has_digit and has_op

def _extract_equations(text: str) -> list[str]:
    # Trước hết normalize: bỏ ngoặc đơn để regex bắt dễ hơn
    t = text.replace("(", " ").replace(")", " ")
    t = _clean_text(t)
    out = []
    for m in EQ_RE.finditer(t):
        a, b, c = m.group(1), m.group(2), m.group(3)
        out.append(f"{a} ? {b} = {c}")
    return out


# =========================
# Core pipeline: binarize -> remove grid -> line segment -> OCR lines
# =========================

@dataclass
class LineOCRResult:
    text: str
    conf: float
    symbols_ok: bool
    lines_total: int
    lines_kept: int
    lines_math: int
    equations: list[str]
    debug_dir: str
    engine: str = "tesseract_line_v3"


def run_ocr(image_path: str, orient_k90: int = 0, debug_dir: str | None = None) -> dict:
    """
    Returns dict matching your Phase01 format:
    {text, confidence, symbols_ok, lines_total, lines_kept, lines_math, equations, engine, debug_dir}
    """

    img0 = cv2.imread(image_path)
    if img0 is None:
        raise FileNotFoundError(f"Cannot read image: {image_path}")

    img0 = _rotate_k90(img0, orient_k90)

    # --- debug folder
    if debug_dir is not None:
        _ensure_dir(debug_dir)

    gray = _to_gray(img0)

    # 1) Denoise nhẹ
    gray_blur = cv2.medianBlur(gray, 3)

    # 2) Binarize: mục tiêu cuối cùng là BLACK text on WHITE
    #    adaptiveThreshold -> ra ảnh chữ trắng nền đen => ta invert lại để chữ đen nền trắng
    bw = cv2.adaptiveThreshold(
        gray_blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV,
        31, 12
    )
    bw_inv = 255 - bw  # giờ chữ đen, nền trắng

    # 3) Remove grid lines (kẻ ô)
    h, w = bw_inv.shape[:2]

    # Dò line theo morphology trên bản bw_inv (chữ đen nền trắng)
    # Ta cần mask của line (đen), nên tạm invert để line thành trắng cho morphology dễ tách
    work = 255 - bw_inv  # chữ+line trắng nền đen

    # horizontal lines
    hk = max(20, w // 25)
    kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1))
    horiz = cv2.morphologyEx(work, cv2.MORPH_OPEN, kernel_h, iterations=1)

    # vertical lines
    vk = max(20, h // 25)
    kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk))
    vert = cv2.morphologyEx(work, cv2.MORPH_OPEN, kernel_v, iterations=1)

    grid = cv2.bitwise_or(horiz, vert)

    # text_only: trừ grid khỏi work
    text_only = cv2.subtract(work, grid)

    # Đưa về black-on-white để OCR & projection
    text_only_bw = 255 - text_only  # chữ đen nền trắng

    # 4) Segment theo dòng bằng horizontal projection
    # text pixels ~ đen (0). Ta chuyển sang mask chữ = 1
    text_mask = (text_only_bw < 200).astype(np.uint8)  # 1 ở vùng đen
    proj = text_mask.sum(axis=1)

    # threshold động theo độ rộng
    thr = max(5, int(0.01 * w))  # 1% chiều rộng
    active = proj > thr

    # gom vùng liên tiếp
    spans = []
    y = 0
    while y < h:
        if not active[y]:
            y += 1
            continue
        y1 = y
        while y < h and active[y]:
            y += 1
        y2 = y
        if (y2 - y1) >= 18:  # min height
            spans.append((y1, y2))

    # merge nếu gần nhau
    merged = []
    for y1, y2 in spans:
        if not merged:
            merged.append([y1, y2])
        else:
            py1, py2 = merged[-1]
            if y1 - py2 <= 8:  # gap nhỏ => gộp
                merged[-1][1] = y2
            else:
                merged.append([y1, y2])

    # 5) OCR từng line (PSM 7). Upscale 2x cho rõ nét
    lines_out = []
    lines_kept = 0
    lines_math = 0
    equations = []

    for idx, (y1, y2) in enumerate(merged):
        pad = 6
        yy1 = max(0, y1 - pad)
        yy2 = min(h, y2 + pad)
        crop = text_only_bw[yy1:yy2, :]

        # upscale
        crop2 = cv2.resize(crop, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)

        conf, txt = _tess_line(crop2, psm=7)
        txt = _clean_text(txt)

        is_math = _looks_like_math_line(txt)
        eqs = _extract_equations(txt) if is_math else []

        keep = is_math and (len(txt) >= 3)
        if keep:
            lines_kept += 1
            lines_math += 1
            equations.extend(eqs)

        lines_out.append((conf, yy1, yy2, keep, txt))

        if debug_dir is not None:
            _save_dbg(Path(debug_dir) / f"line_{idx:02d}_y{yy1}_{yy2}_k{int(keep)}.png", crop2)

    # Tổng hợp
    kept_text = "\n".join([t for (c, a, b, k, t) in lines_out if k and t]).strip()
    confs = [c for (c, a, b, k, t) in lines_out if k and t]
    conf_mean = float(np.mean(confs)) if confs else 0.0

    symbols_ok = True if equations else False

    if debug_dir is not None:
        _save_dbg(Path(debug_dir) / "00_gray.png", gray)
        _save_dbg(Path(debug_dir) / "01_bwInv_work.png", work)
        _save_dbg(Path(debug_dir) / "02_grid.png", grid)
        _save_dbg(Path(debug_dir) / "03_text_only.png", text_only)
        _save_dbg(Path(debug_dir) / "04_text_only_bw.png", text_only_bw)

    res = LineOCRResult(
        text=kept_text,
        conf=conf_mean,
        symbols_ok=symbols_ok,
        lines_total=len(lines_out),
        lines_kept=lines_kept,
        lines_math=lines_math,
        equations=equations,
        debug_dir=str(debug_dir or ""),
    )

    return {
        "engine": res.engine,
        "text": res.text,
        "confidence": res.conf,
        "symbols_ok": res.symbols_ok,
        "lines_total": res.lines_total,
        "lines_kept": res.lines_kept,
        "lines_math": res.lines_math,
        "equations": res.equations,
        "debug_dir": res.debug_dir,
    }

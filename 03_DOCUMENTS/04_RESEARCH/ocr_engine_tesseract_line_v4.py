import re
from pathlib import Path
import cv2
import numpy as np
import pytesseract

ALLOWED_RE = re.compile(r'^[0-9\(\)\+\-\=\s\.xX]+$')

def _ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def _binarize_inv(gray: np.ndarray) -> np.ndarray:
    # chữ + vạch = trắng (255) trên nền đen (0)
    return cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        35, 15
    )

def _extract_grid(bin_inv: np.ndarray) -> np.ndarray:
    h, w = bin_inv.shape[:2]
    # kernel dài để chỉ bắt vạch kẻ ô (dài), không bắt dấu trừ (ngắn)
    hk = max(35, w // 18)     # ~ 50-60 khi w=960
    vk = max(35, h // 18)

    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk))

    horiz = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, h_kernel, iterations=1)
    vert  = cv2.morphologyEx(bin_inv, cv2.MORPH_OPEN, v_kernel, iterations=1)

    grid = cv2.bitwise_or(horiz, vert)
    # dilate nhẹ để “ăn” hết độ dày vạch trước khi trừ
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3,3)), iterations=1)
    return grid

def _text_mask_from_bin(bin_inv: np.ndarray, grid: np.ndarray) -> np.ndarray:
    # text_mask = (chữ+vạch) - vạch  => còn chữ
    text = cv2.bitwise_and(bin_inv, cv2.bitwise_not(grid))
    # nối nét chữ nhẹ (đừng mạnh kẻo dính dòng)
    text = cv2.dilate(text, cv2.getStructuringElement(cv2.MORPH_RECT, (2,2)), iterations=1)
    return text

def _segment_rows(text_mask: np.ndarray) -> list[tuple[int,int]]:
    h, w = text_mask.shape[:2]
    ink = (text_mask > 0).astype(np.uint8)
    proj = ink.sum(axis=1).astype(np.float32)

    # smooth
    k = 9
    proj_s = np.convolve(proj, np.ones(k)/k, mode="same")

    thr = max(8, int(0.01 * w))  # w=960 -> ~9-10
    rows = []
    in_run = False
    y0 = 0
    for y in range(h):
        if (proj_s[y] > thr) and not in_run:
            in_run = True
            y0 = y
        elif (proj_s[y] <= thr) and in_run:
            y1 = y
            in_run = False
            if y1 - y0 >= 18:  # bỏ run quá mỏng
                rows.append((y0, y1))
    if in_run:
        y1 = h
        if y1 - y0 >= 18:
            rows.append((y0, y1))

    # merge gap nhỏ
    merged = []
    for a,b in rows:
        if not merged:
            merged.append([a,b])
        else:
            if a - merged[-1][1] <= 10:
                merged[-1][1] = b
            else:
                merged.append([a,b])

    return [(a,b) for a,b in merged]

def _split_two_columns(mask_band: np.ndarray) -> int:
    h, w = mask_band.shape[:2]
    ink = (mask_band > 0).astype(np.uint8)
    vproj = ink.sum(axis=0).astype(np.float32)

    l = int(0.35*w)
    r = int(0.65*w)
    if r <= l:
        return w//2
    x_cut = int(np.argmin(vproj[l:r]) + l)
    return x_cut

def _tight_bbox(mask: np.ndarray, pad: int = 4):
    ys, xs = np.where(mask > 0)
    if len(xs) == 0 or len(ys) == 0:
        return None
    x0, x1 = xs.min(), xs.max()
    y0, y1 = ys.min(), ys.max()
    return max(0,x0-pad), max(0,y0-pad), min(mask.shape[1], x1+pad), min(mask.shape[0], y1+pad)

def _prep_for_tesseract(gray: np.ndarray) -> np.ndarray:
    # tesseract thích chữ đen nền trắng
    th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    return th

def _tess_line(img_bw: np.ndarray, psm: int = 7) -> tuple[float, str]:
    cfg = (
        f'--oem 3 --psm {psm} '
        f'-c tessedit_char_whitelist=0123456789()+=-xX. '
        f'-c preserve_interword_spaces=1'
    )
    data = pytesseract.image_to_data(img_bw, output_type=pytesseract.Output.DICT, config=cfg)

    confs = []
    words = []
    for c, w in zip(data.get("conf", []), data.get("text", [])):
        try:
            ci = float(c)
        except:
            continue
        if ci >= 0 and str(w).strip():
            confs.append(ci/100.0)
            words.append(str(w))
    text = " ".join(words).strip()
    conf = float(np.mean(confs)) if confs else 0.0
    return conf, text

def run_ocr(image_path: str, debug_dir: str | None = None):
    p = Path(image_path)
    img = cv2.imread(str(p))
    if img is None:
        raise FileNotFoundError(image_path)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    bin_inv = _binarize_inv(gray)
    grid = _extract_grid(bin_inv)
    text_mask = _text_mask_from_bin(bin_inv, grid)

    if debug_dir:
        d = Path(debug_dir)
        _ensure_dir(d)
        cv2.imwrite(str(d / f"01_gray_{p.stem}.png"), gray)
        cv2.imwrite(str(d / f"02_binInv_{p.stem}.png"), bin_inv)
        cv2.imwrite(str(d / f"03_grid_{p.stem}.png"), grid)
        cv2.imwrite(str(d / f"04_textMask_{p.stem}.png"), text_mask)

    rows = _segment_rows(text_mask)

    line_results = []
    for i, (y0, y1) in enumerate(rows):
        pad_y = 6
        a = max(0, y0 - pad_y)
        b = min(text_mask.shape[0], y1 + pad_y)

        mask_band = text_mask[a:b, :]
        x_cut = _split_two_columns(mask_band)

        for col_idx, (xa, xb) in enumerate([(0, max(0, x_cut-6)), (min(text_mask.shape[1], x_cut+6), text_mask.shape[1])]):
            m = mask_band[:, xa:xb]
            bb = _tight_bbox(m, pad=6)
            if bb is None:
                continue
            x0, y0b, x1, y1b = bb

            # crop theo gray tương ứng
            crop_gray = gray[a:b, :][:, xa:xb][y0b:y1b, x0:x1]
            bw = _prep_for_tesseract(crop_gray)

            conf, text = _tess_line(bw, psm=7)
            symbols_ok = bool(text) and bool(ALLOWED_RE.match(text))

            if debug_dir:
                d = Path(debug_dir)
                _ensure_dir(d)
                cv2.imwrite(str(d / f"line_{p.stem}_{i:03d}_{col_idx}_bw.png"), bw)

            line_results.append({
                "row": i,
                "col": col_idx,
                "bbox": [int(xa+x0), int(a+y0b), int(xa+x1), int(a+y1b)],
                "conf": float(conf),
                "text": text,
                "symbols_ok": bool(symbols_ok),
            })

    # summary
    kept = [r for r in line_results if r["text"]]
    conf_avg = float(np.mean([r["conf"] for r in kept])) if kept else 0.0
    symbols_ok = bool(kept) and (sum(1 for r in kept if r["symbols_ok"]) / len(kept) >= 0.7)

    # equations count (rất thô)
    eqs = [r for r in kept if ("=" in r["text"]) and any(ch.isdigit() for ch in r["text"])]

    return {
        "engine": "tesseract_line_v4",
        "conf": conf_avg,
        "symbols_ok": symbols_ok,
        "lines_total": len(line_results),
        "lines_kept": len(kept),
        "equations_total": len(eqs),
        "preview": "\n".join([r["text"] for r in kept[:10]]),
        "lines": line_results,
    }

# main_debug_signal_gate_v1_1.py
from __future__ import annotations
import json
from pathlib import Path

import cv2
import numpy as np

ROOT_V10_SYSTEM = Path(r"D:\V10_SYSTEM")
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = ROOT_V10_SYSTEM / "02_TASKLOADERS" / "PHASE01_V6_1" / "output"
DBG_DIR = OUT_DIR / "debug_signal_gate_v1_1"

def _ensure_dirs():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    DBG_DIR.mkdir(parents=True, exist_ok=True)

def _binarize(gray: np.ndarray) -> np.ndarray:
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    bw = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        35, 10
    )
    return bw

def _grid_masks_stronger(bw: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Grid mask mạnh hơn V1:
    - kernel dài hơn
    - dilate grid trước khi trừ (để ăn hết grid sót)
    - ink cleanup để bỏ nét mảnh (grid residual)
    """
    h, w = bw.shape[:2]

    # mạnh hơn V1: kernel dài hơn
    hk = max(35, w // 18)   # ngang
    vk = max(35, h // 18)   # dọc

    horiz = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1)))
    vert  = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk)))
    grid = cv2.bitwise_or(horiz, vert)

    # ăn thêm grid sót
    grid = cv2.dilate(grid, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)), iterations=1)

    ink = cv2.bitwise_and(bw, cv2.bitwise_not(grid))

    # ink cleanup: bỏ nét mảnh (grid residual) bằng opening nhỏ
    ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)), iterations=1)

    return grid, ink

def _horizontal_projection_peaks(ink: np.ndarray) -> tuple[int, np.ndarray]:
    proj = ink.sum(axis=1).astype(np.float32)
    if proj.max() > 0:
        proj = proj / proj.max()

    k = 21
    sm = np.convolve(proj, np.ones(k, dtype=np.float32) / k, mode="same")

    # ngưỡng động: dựa theo median để tránh “đỉnh giả do grid”
    med = float(np.median(sm))
    thr = max(0.18, med * 2.5)

    peaks = 0
    for i in range(1, len(sm) - 1):
        if sm[i] > thr and sm[i] >= sm[i - 1] and sm[i] >= sm[i + 1]:
            peaks += 1

    return peaks, sm

def _equal_like_count(ink: np.ndarray) -> int:
    edges = cv2.Canny(ink, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=70,
                            minLineLength=28, maxLineGap=4)
    if lines is None:
        return 0

    horiz = []
    for x1, y1, x2, y2 in lines[:, 0]:
        dx, dy = abs(x2 - x1), abs(y2 - y1)
        if dx >= 28 and dy <= 2:
            y = int((y1 + y2) / 2)
            xL, xR = min(x1, x2), max(x1, x2)
            horiz.append((y, xL, xR))

    if len(horiz) < 2:
        return 0

    horiz.sort()
    eq = 0
    for i in range(len(horiz) - 1):
        y1, a1, b1 = horiz[i]
        y2, a2, b2 = horiz[i + 1]
        if 4 <= (y2 - y1) <= 16:
            overlap = min(b1, b2) - max(a1, a2)
            if overlap >= 22:
                eq += 1
    return eq

def _numeric_blob_ratio(ink: np.ndarray) -> tuple[float, int, int]:
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    if num_labels <= 1:
        return 0.0, 0, 0

    total = 0
    good = 0
    for i in range(1, num_labels):
        x, y, w, h, area = stats[i]
        if area < 18:
            continue
        if w > 220 or h > 220:
            continue
        total += 1

        ar = w / float(h + 1e-6)
        fill = area / float(w * h + 1e-6)
        if 0.25 <= ar <= 4.0 and fill >= 0.20:
            good += 1

    ratio = (good / total) if total else 0.0
    return ratio, good, total

def signal_gate(image_path: Path, debug: bool = True) -> dict:
    img = cv2.imread(str(image_path))
    if img is None:
        return {"ok": False, "reason": "READ_FAIL"}

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bw = _binarize(gray)
    grid, ink = _grid_masks_stronger(bw)

    grid_ratio = float(grid.mean() / 255.0)
    ink_ratio  = float(ink.mean() / 255.0)

    peaks, proj = _horizontal_projection_peaks(ink)
    eq_like = _equal_like_count(ink)
    blob_ratio, blob_good, blob_total = _numeric_blob_ratio(ink)

    # ====== PASS RULE (siết lại) ======
    # 1) phải có ink đủ lớn
    # 2) phải có tín hiệu toán tối thiểu: (=) hoặc blob số đủ nhiều
    ink_ok = ink_ratio >= 0.012
    math_hint = (eq_like >= 1) or (blob_ratio >= 0.12 and blob_good >= 8)
    lines_ok = peaks >= 4

    # score chỉ để debug, quyết định theo rule
    score = (
        1.2 * (1 if lines_ok else 0) +
        0.6 * min(eq_like, 6) +
        2.0 * blob_ratio -
        1.6 * min(grid_ratio * 2.2, 1.0)
    )

    decision = "FAIL_SIGNAL"
    if ink_ok and lines_ok and math_hint:
        decision = "PASS_SIGNAL"

    out = {
        "image": image_path.name,
        "grid_ratio": round(grid_ratio, 4),
        "ink_ratio": round(ink_ratio, 4),
        "peaks": int(peaks),
        "equal_like": int(eq_like),
        "blob_ratio": round(blob_ratio, 4),
        "blob_good": int(blob_good),
        "blob_total": int(blob_total),
        "score": round(float(score), 3),
        "decision": decision,
        "rule": {
            "ink_ok": bool(ink_ok),
            "lines_ok": bool(lines_ok),
            "math_hint": bool(math_hint),
        }
    }

    if debug:
        stem = image_path.stem
        cv2.imwrite(str(DBG_DIR / f"{stem}_01_bw.png"), bw)
        cv2.imwrite(str(DBG_DIR / f"{stem}_02_grid.png"), grid)
        cv2.imwrite(str(DBG_DIR / f"{stem}_03_ink.png"), ink)

        h = bw.shape[0]
        proj_img = np.zeros((h, 300), dtype=np.uint8)
        for y in range(h):
            x = int(min(299, max(0, proj[y] * 299)))
            proj_img[y, :x] = 255
        cv2.imwrite(str(DBG_DIR / f"{stem}_04_proj.png"), proj_img)

    return out

def main():
    _ensure_dirs()
    print("[DEBUG] sample_dir =", SAMPLE_DIR, "exists=", SAMPLE_DIR.exists())
    targets = sorted(SAMPLE_DIR.glob("IMG_*.jpg"))
    print("[DEBUG] targets =", len(targets))

    results = []
    for p in targets:
        print("\n=== RUN:", p, "===")
        r = signal_gate(p, debug=True)
        print("DECISION:", r["decision"],
              "score=", r["score"],
              "grid=", r["grid_ratio"],
              "ink=", r["ink_ratio"],
              "peaks=", r["peaks"],
              "eq=", r["equal_like"],
              "blob=", r["blob_ratio"],
              "rule=", r["rule"])
        results.append(r)

    out_json = OUT_DIR / "signal_gate_v1_1_results.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print("\n[DONE] wrote:", out_json)
    print("[DEBUG] debug folder:", DBG_DIR)

if __name__ == "__main__":
    main()

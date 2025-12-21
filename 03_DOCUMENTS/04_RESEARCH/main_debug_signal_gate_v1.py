# main_debug_signal_gate_v1.py
from __future__ import annotations
import json
from pathlib import Path

import cv2
import numpy as np

ROOT_V10_SYSTEM = Path(r"D:\V10_SYSTEM")
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = ROOT_V10_SYSTEM / "02_TASKLOADERS" / "PHASE01_V6_1" / "output"
DBG_DIR = OUT_DIR / "debug_signal_gate_v1"

def _ensure_dirs():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    DBG_DIR.mkdir(parents=True, exist_ok=True)

def _binarize(gray: np.ndarray) -> np.ndarray:
    # Nhẹ thôi, không “tẩy” mạnh
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    bw = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        35, 10
    )
    return bw

def _grid_masks(bw: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Tách grid (đường thẳng dài) vs ink (phần còn lại).
    """
    h, w = bw.shape[:2]

    # kernel cho grid: ưu tiên line dài
    hk = max(25, w // 25)   # ngang
    vk = max(25, h // 25)   # dọc

    horiz = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (hk, 1)))
    vert  = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, vk)))
    grid = cv2.bitwise_or(horiz, vert)

    ink = cv2.bitwise_and(bw, cv2.bitwise_not(grid))
    return grid, ink

def _horizontal_projection_peaks(ink: np.ndarray) -> tuple[int, np.ndarray]:
    """
    Đếm số “đỉnh” theo chiều ngang -> proxy số dòng có chữ.
    """
    proj = ink.sum(axis=1).astype(np.float32)
    if proj.max() > 0:
        proj = proj / proj.max()

    # làm mượt
    k = 21
    kernel = np.ones(k, dtype=np.float32) / k
    sm = np.convolve(proj, kernel, mode="same")

    # peak = vượt ngưỡng và là cực đại cục bộ
    thr = 0.18
    peaks = 0
    for i in range(1, len(sm) - 1):
        if sm[i] > thr and sm[i] >= sm[i - 1] and sm[i] >= sm[i + 1]:
            peaks += 1

    return peaks, sm

def _equal_like_count(ink: np.ndarray) -> int:
    """
    Heuristic đếm dấu '=' kiểu hình học:
    tìm 2 nét ngang ngắn song song gần nhau.
    (Không cần chuẩn OCR)
    """
    # lấy edges
    edges = cv2.Canny(ink, 50, 150)

    # Hough line segments
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=60,
                            minLineLength=20, maxLineGap=5)
    if lines is None:
        return 0

    # gom các đoạn ngang
    horiz = []
    for x1, y1, x2, y2 in lines[:, 0]:
        dx, dy = abs(x2 - x1), abs(y2 - y1)
        if dx >= 25 and dy <= 2:  # gần ngang
            y = int((y1 + y2) / 2)
            xL, xR = min(x1, x2), max(x1, x2)
            horiz.append((y, xL, xR))

    if len(horiz) < 2:
        return 0

    horiz.sort()
    eq = 0
    # đếm cặp 2 line gần nhau theo y, chồng nhau theo x
    for i in range(len(horiz) - 1):
        y1, a1, b1 = horiz[i]
        y2, a2, b2 = horiz[i + 1]
        if 3 <= (y2 - y1) <= 18:
            overlap = min(b1, b2) - max(a1, a2)
            if overlap >= 18:
                eq += 1
    return eq

def _numeric_blob_ratio(ink: np.ndarray) -> float:
    """
    Đếm blob “khá tròn/khá cong” so với tổng blob.
    """
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    if num_labels <= 1:
        return 0.0

    total = 0
    roundish = 0
    for i in range(1, num_labels):
        x, y, w, h, area = stats[i]
        if area < 15:
            continue
        if w > 200 or h > 200:
            continue
        total += 1

        ar = w / float(h + 1e-6)
        fill = area / float(w * h + 1e-6)
        # blob kiểu số thường: ar vừa phải, fill không quá thấp
        if 0.25 <= ar <= 4.0 and fill >= 0.18:
            roundish += 1

    return (roundish / total) if total else 0.0

def signal_gate(image_path: Path, debug: bool = True) -> dict:
    img = cv2.imread(str(image_path))
    if img is None:
        return {"ok": False, "reason": "READ_FAIL"}

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bw = _binarize(gray)
    grid, ink = _grid_masks(bw)

    grid_ratio = float(grid.mean() / 255.0)  # 0..1
    ink_ratio  = float(ink.mean() / 255.0)

    peaks, proj = _horizontal_projection_peaks(ink)
    eq_like = _equal_like_count(ink)
    blob_ratio = _numeric_blob_ratio(ink)

    # scoring (tạm thời, sẽ tune theo data)
    score = (
        1.8 * (1 if peaks >= 6 else 0) +
        0.6 * min(eq_like, 6) +
        2.0 * blob_ratio -
        1.2 * min(grid_ratio * 2.0, 1.0)
    )

    decision = "FAIL_SIGNAL"
    if score >= 1.6 and ink_ratio >= 0.015:
        decision = "PASS_SIGNAL"

    out = {
        "image": image_path.name,
        "grid_ratio": round(grid_ratio, 4),
        "ink_ratio": round(ink_ratio, 4),
        "signal_lines(peaks)": int(peaks),
        "equal_like": int(eq_like),
        "numeric_blob_ratio": round(blob_ratio, 4),
        "score": round(float(score), 3),
        "decision": decision,
    }

    if debug:
        stem = image_path.stem
        cv2.imwrite(str(DBG_DIR / f"{stem}_01_bw.png"), bw)
        cv2.imwrite(str(DBG_DIR / f"{stem}_02_grid.png"), grid)
        cv2.imwrite(str(DBG_DIR / f"{stem}_03_ink.png"), ink)

        # vẽ projection để nhìn “đỉnh”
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
    results = []

    targets = sorted(SAMPLE_DIR.glob("IMG_*.jpg"))
    print("[DEBUG] targets =", len(targets))

    for p in targets:
        print("\n=== RUN:", p, "===")
        r = signal_gate(p, debug=True)
        print("DECISION:", r.get("decision"), "score=", r.get("score"), "grid=", r.get("grid_ratio"))
        results.append(r)

    out_json = OUT_DIR / "signal_gate_v1_results.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print("\n[DONE] wrote:", out_json)
    print("[DEBUG] debug folder:", DBG_DIR)

if __name__ == "__main__":
    main()

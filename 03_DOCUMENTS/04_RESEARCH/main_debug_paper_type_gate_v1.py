from pathlib import Path
import cv2
import numpy as np

def grid_density_score(bgr):
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    bw = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 10
    )
    bw_inv = 255 - bw

    h, w = bw_inv.shape[:2]
    k_h = max(20, w // 25)   # kernel ngang
    k_v = max(20, h // 25)   # kernel dọc

    horiz = cv2.morphologyEx(
        bw_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (k_h, 1))
    )
    vert = cv2.morphologyEx(
        bw_inv, cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, k_v))
    )

    grid_mask = cv2.bitwise_or(horiz, vert)
    grid_ratio = float((grid_mask > 0).mean())  # 0..1
    return grid_ratio, grid_mask

def classify_paper(grid_ratio):
    if grid_ratio >= 0.08:
        return "OLY_DENSE_REJECT_PHASE1"
    if grid_ratio > 0.03:
        return "LINED_OR_LIGHT_GRID_OK"
    return "PLAIN_OR_VERY_LIGHT_OK"

def main():
    print("[DEBUG] script_file =", __file__)
    root = Path(r"D:\V10_SYSTEM")
    sample_dir = root / "sample_images"

    print("[DEBUG] sample_dir =", sample_dir, "exists=", sample_dir.exists())

    # Tự lấy tất cả IMG_*.jpg
    targets = sorted([p.name for p in sample_dir.glob("IMG_*.jpg")])
    print("[DEBUG] targets =", len(targets))

    if not targets:
        print("[WARN] Không tìm thấy IMG_*.jpg trong sample_images.")
        return

    for t in targets:
        img_path = sample_dir / t
        bgr = cv2.imread(str(img_path))
        if bgr is None:
            print(f"{t}: [READ_FAIL]")
            continue

        grid_ratio, _ = grid_density_score(bgr)
        cls = classify_paper(grid_ratio)
        print(f"{t}: grid_ratio={grid_ratio:.4f} => {cls}")

if __name__ == "__main__":
    main()

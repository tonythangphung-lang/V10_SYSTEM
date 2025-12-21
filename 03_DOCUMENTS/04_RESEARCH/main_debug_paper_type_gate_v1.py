from pathlib import Path
import cv2
import numpy as np

def grid_density_score(bgr):
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (3,3), 0)

    bw = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 9
    )
    bw_inv = 255 - bw
    h, w = bw_inv.shape[:2]

    # kernels tuned for "line extraction"
    k_h = max(25, w // 30)
    k_v = max(25, h // 30)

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
    # Ngưỡng này thầy có thể chỉnh sau khi đo 20 ảnh
    # gợi ý: ô ly dày thường grid_ratio khá cao
    if grid_ratio >= 0.08:
        return "OLY_DENSE_REJECT_PHASE1"
    if grid_ratio >= 0.03:
        return "LINED_OR_LIGHT_GRID_OK"
    return "PLAIN_OR_VERY_LIGHT_OK"

from pathlib import Path

def main():
    root = Path(r"D:\V10_SYSTEM")
    sample_dir = root / "sample_images"

    # Cách 1: tự lấy tất cả IMG_*.jpg trong sample_images
    targets = sorted([p.name for p in sample_dir.glob("IMG_*.jpg")])

    for t in targets:
        img_path = sample_dir / t
        # ... phần xử lý cũ của thầy ở đây ...
        # gate_one(img_path) hoặc code grid_ratio hiện có

if __name__ == "__main__":
    main()


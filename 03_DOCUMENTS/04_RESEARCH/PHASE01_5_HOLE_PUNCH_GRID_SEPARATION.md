# PHASE01_5_HOLE_PUNCH_GRID_SEPARATION

## 0. Mục tiêu
Tạo nhánh "Phase 1.5 – Hole Punch" để tách chữ viết tay khỏi giấy ô ly bằng tín hiệu hình học/độ dày nét,
giảm phụ thuộc OCR ở bước đầu và tăng tỉ lệ ảnh đủ điều kiện cho Phase 1/DoD tầng B.

## 1. Bối cảnh & vấn đề
- Phase 1 OCR-centric thất bại thực tế vì grid ô ly lấn át chữ => OCR rỗng hoặc sai dấu/sai số.
- Nhiều biến thể gridkill/inpaint/CLAHE/FFT đã thử (~40) nhưng không ổn định trên ảnh dense/flash/glare.
- Cần "chia để trị": giấy thường (dễ) vs giấy ô ly (khó). Ô ly cần nhánh riêng.

## 2. Định nghĩa “Hole Punch”
"Hole Punch" = tạo mask chữ (INK_PROTECT_MASK) + mask lưới (GRID_MASK) bằng đặc trưng:
- độ dày nét (stroke width),
- tính thẳng & độ dài (linearity/length),
- cấu trúc lặp (grid spacing / periodicity) nếu đáng tin.

Sau đó: loại GRID_MASK bằng remove+inpaint có bảo vệ chữ.

## 3. Input/Output
### Input
- 1 ảnh bài làm (jpg/png), có thể flash/no-flash, có thể nghiêng.
### Output
- clean_image (ưu tiên giữ chữ) + debug bundle:
  - ink_mask.png
  - grid_mask.png
  - ink_protect_mask.png
  - removed_grid.png
  - inpainted.png
  - metrics.json

## 4. Metrics bắt buộc (để routing)
- grid_ratio
- ink_ratio
- ink_after_grid_ratio
- glare_ratio
- sharpness
- ink_bg_gap
- (optional) stroke_width_stats: mean/p50/p90

## 5. Pipeline đề xuất (v1)
### Step A — Normalize
- Gray + CLAHE nhẹ (tuỳ gate)
- Deskew nhẹ (nếu cần)

### Step B — Build INK mask (candidate)
- Adaptive threshold -> ink_candidate
- Morph close/open nhỏ để nối nét chữ

### Step C — Stroke width map (hole punch core)
- Skeleton(ink_candidate)
- DistanceTransform on ink_candidate
- thickness_at_skeleton = 2 * DT(skeleton)
- Reconstruct thickness_map
- Rule: pixels with thickness >= T_thick => INK_PROTECT_MASK
- T_thick auto theo percentile (p60/p70) hoặc theo paper-profile

### Step D — Build GRID mask
- Morph line-extract (h/v kernels) trên ảnh nhị phân
- OR với Hough lines (tuỳ chọn)
- Loại bỏ những line pixels trùng INK_PROTECT_MASK (bảo vệ chữ)

### Step E — Remove grid + inpaint
- removed = image with GRID_MASK pixels removed (set to bg)
- inpaint 1-2 pass (khác kernel cho line dày vs mảnh)

### Step F — OCR check (chỉ để scoring, không quyết định cuối)
- run tesseract_math_v5 (hoặc engine hiện tại)
- xuất ocr_conf/digits/ops/valid_equations/consistency

## 6. DoD (2 tầng)
### Tầng A (Routing / “đủ để thử OCR”)
- (grid_ratio giảm) AND (ink_after_grid_ratio tăng) AND glare_ratio dưới ngưỡng

### Tầng B (đủ để bước sau chấm bài)
PASS_HARD:
- ocr_conf ≥ 0.22, digits ≥ 8, ops ≥ 3
- valid_equations ≥ 3
- consistency pass (LHS=RHS cho các eq parse được)

PASS_SOFT:
- ocr_conf ≥ 0.12, digits ≥ 8, ops ≥ 3
- valid_equations ≥ 1
- consistency pass

## 7. Test plan
- Bộ 16 ảnh hiện tại + ảnh mới (17-20)
- Báo cáo theo template DoD, tuyệt đối không phán cảm giác.
- So sánh 3 route:
  1) baseline gridkill
  2) signal gate + gridkill
  3) hole punch (Phase 1.5)

## 8. Rủi ro
- chữ mỏng (bút chì) có thickness gần grid
- glare làm threshold sai
- line-extract ăn vào chữ nếu INK_PROTECT_MASK yếu

## 9. Next actions
- Implement v1: phase01_5_hole_punch.py + main_debug_hole_punch_v1.py
- Integrate routing: LIGHT_GATE -> (HOLE_PUNCH | PHASE1 | 4V10)


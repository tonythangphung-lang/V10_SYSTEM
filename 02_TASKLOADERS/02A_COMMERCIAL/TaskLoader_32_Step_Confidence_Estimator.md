# TASK 32 — STEP CONFIDENCE ESTIMATOR

## 1. Mục tiêu
Đánh giá độ tin cậy từng bước reasoning:
- 0–20: nguy cơ sai
- 20–60: cần xem lại
- 60–90: bước an toàn
- 90–100: bước chắc chắn

## 2. Output
- confidence_map.json
- flagged_steps.md

## 3. Lợi ích
- Dùng trong Multi-V10 consensus
- Giảm lỗi do tự tin quá mức

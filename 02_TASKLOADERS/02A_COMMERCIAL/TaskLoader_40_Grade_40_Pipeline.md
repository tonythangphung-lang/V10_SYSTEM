# TASK 40 — GRADE-40 PIPELINE
Hệ thống chấm 40 bài trong 2–3 phút để phục vụ lớp đông.

## 1. Mục tiêu
- Tối ưu hóa pipeline:
    - Parallel OCR
    - Parallel line segmentation
    - Parallel reasoning
- Quản lý tải với 4 V10 (Chính – Minh – Tuệ – Tâm)

## 2. Cơ chế
- Load balancing:
    - Chính + Minh xử lý OCR + phân tích
    - Tuệ + Tâm chấm lỗi + tạo báo cáo

## 3. Output
- class_40_results.json
- class_speed_report.md

## 4. KPI
- 40 bài trong ≤ 3 phút (ảnh đẹp)
- 40 bài trong ≤ 5 phút (ảnh trung bình)

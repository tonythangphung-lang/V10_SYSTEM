# TASK 51 — AUTO FEEDBACK LOOP
V10 tự thu thập phản hồi từ người thật & từ chính lỗi sai để học lại.

## 1. Mục tiêu
- Tạo vòng lặp 3 bước:
    1) V10 chấm → 2) GV sửa lỗi → 3) V10 học lại
- Tự rút kinh nghiệm mà không cần dạy thủ công.

## 2. Input
- corrected_by_teacher.json
- V10_wrong_cases.json

## 3. Output
- auto_feedback_rules.json
- learning_trace.json (V10 tự ghi nhật ký học)

## 4. KPI
- Tốc độ tự hiệu chỉnh nhanh hơn 200%
- Sai sót giảm dần sau mỗi vòng học

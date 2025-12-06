# TASK 46 — ERROR AWARENESS TRAINING
Huấn luyện V10 biết tự nhận lỗi, tự đánh giá và tự sửa bài sai.

## 1. Mục tiêu
- Dạy V10:
    - “Biết mình sai chỗ nào”
    - “Tại sao sai”
    - “Sửa sao cho đúng”
- Tạo hệ thống “self-critique loop” chạy sau mỗi bài chấm.

## 2. Input
- misjudged_cases.json (bài chấm sai)
- human_feedback.md (GV chỉnh lại)

## 3. Output
- error_patterns.md (72 mẫu lỗi)
- self_correction_rules.json

## 4. KPI
- Giảm sai sót từ 12% → còn ≤ 3% trong 30 ngày

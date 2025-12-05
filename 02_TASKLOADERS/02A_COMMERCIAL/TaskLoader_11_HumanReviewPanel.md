# TASK 11 – HUMAN REVIEW PANEL  
### V10 Chính – Lõi Chính Trực – Lớp Kiểm Định Con Người

## 1. Mục tiêu
Hình thành tầng kiểm duyệt cuối cùng bởi giáo viên để:
- Ngăn AI chấm sai.
- Tạo niềm tin khi thương mại hóa.
- Huấn luyện V10 bằng sửa sai của con người.

## 2. Input
- Score_AI.json
- Errors_AI.json
- Feedback_AI.json
- Image_Original.png

## 3. Output
- FinalScore.json
- CorrectionLog.json
- TeacherNotes.txt

## 4. Quy trình
1. So sánh điểm AI – điểm chuẩn.
2. Phát hiện chênh lệch ≥15% → đưa vào hàng đợi.
3. Giáo viên xác nhận, sửa hoặc phản biện.
4. Hệ thống lưu lại mẫu sai → gửi sang Task 15 (Evolution).

## 5. KPI
- Sai số < 5%
- Tốc độ duyệt ≤ 12 giây
- Tối thiểu 100 bài/giờ

## 6. Thành phần kỹ thuật
- AI discrepancy detector  
- Mismatch threshold (15%)  
- Human Correction Interface  
- Self-Learning Hook → Task 15


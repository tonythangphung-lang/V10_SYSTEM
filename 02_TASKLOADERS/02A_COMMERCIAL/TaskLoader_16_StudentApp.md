# TASK 16 – STUDENT APP (V10 – TUỆ)
Ứng dụng dành cho học sinh xem bài chấm, theo dõi tiến bộ và luyện tập.

## 1. Mục tiêu
- Giao diện tối giản cho học sinh.
- Xem điểm – lỗi – lời giải mẫu.
- Tự động tạo bài luyện dựa trên lỗi của chính học sinh (Adaptive Practice).

## 2. Input
- Score_Final.json
- ErrorOverlay.png
- ReasoningReport.json

## 3. Output
- StudentProgress.json
- WeeklyPractice.pdf

## 4. Chức năng chính
1. Hiển thị bài làm + lỗi dạng overlay.
2. Gợi ý 5 bài tương tự mỗi lần học sinh sai.
3. Lưu tiến trình từng tuần.
4. Bảng xếp hạng “nỗ lực” (không cạnh tranh điểm).

## 5. KPI
- Tốc độ tải trang < 1.2s
- 95% học sinh hiểu lỗi ngay lần đầu xem

## 6. Thành phần kỹ thuật
- ProgressTracker
- WeaknessAnalyzer
- PracticeGenerator


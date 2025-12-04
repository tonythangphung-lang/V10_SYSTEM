# TASK 17 – TEACHER APP (V10 – CHÍNH)

## 1. Mục tiêu
- Công cụ cho giáo viên quản lý lớp, xem lỗi theo thống kê, xuất báo cáo chuyên sâu.
- Tăng năng suất chấm – dạy – báo cáo.

## 2. Input
- ClassScores.json
- ErrorDistribution.json
- EvolutionLog.json

## 3. Output
- ClassReport.pdf
- PerStudent_Report.pdf
- TeachingNotes.md

## 4. Chức năng chính
1. Thống kê lỗi theo lớp – theo dạng bài – theo tuần.
2. Heatmap lỗi của cả lớp.
3. Xuất báo cáo dạy bù: “Những dạng cần ôn lại”.
4. In ấn hàng loạt PDF cho cả lớp.

## 5. KPI
- Báo cáo lớp < 10 giây
- Giáo viên hiểu toàn bộ lớp chỉ trong 3 phút

## 6. Thành phần kỹ thuật
- ClassAnalyticsEngine
- PatternHeatmapBuilder
- PDFBatchGenerator


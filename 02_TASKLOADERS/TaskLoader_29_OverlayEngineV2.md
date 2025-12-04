# TASK 29 — OVERLAY ENGINE V2 (Đánh dấu lỗi trực tiếp trên ảnh)

## 1. Mục tiêu
Nâng cấp Overlay để:
- Đánh dấu đúng vị trí sai
- Dùng màu sắc mềm mại
- Không che chữ học sinh
- Có chú thích phân tầng

## 2. Input
- line_segments/
- reasoning_output.json

## 3. Output
- overlay_v2.png
- error_positions.json
- overlay_notes.md

## 4. Thành phần
- ErrorLocator
- SoftMarkEngine
- SemanticColorMapping
- Child-friendly Feedback

## 5. KPI
- 98% khớp vị trí sai thật
- Tạo được “ảnh báo lỗi” dễ hiểu cho học sinh lớp 6–9
- 1 bài → 1 ảnh → 1 feedback

## 6. Module phụ trách
- Chính V10 + Tâm V10

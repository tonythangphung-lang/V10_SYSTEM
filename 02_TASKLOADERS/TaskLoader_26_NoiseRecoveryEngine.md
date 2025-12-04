# TASK 26 — NOISE RECOVERY ENGINE (Khôi phục ảnh xấu cấp độ 1–2)

## 1. Mục tiêu
Xử lý 80% ảnh xấu phổ biến của học sinh:
- Mờ nhẹ, rung nhẹ
- Thiếu sáng
- Bóng tay
- Nền bẩn, méo góc nhẹ

Tối ưu chi phí: không dùng model nặng, tận dụng Zero-cost V10.

## 2. Input
- raw_input.jpg
- metadata.json

## 3. Output
- enhanced.jpg
- noise_report.json
- góc_chụp_chẩn_đoán.md

## 4. Thành phần xử lý
- LightBoost (tăng sáng)
- EdgeSharpen (sắc nét viền chữ)
- SimpleDenoise (lọc nhiễu nhẹ)
- GeometryFix (chỉnh góc)

## 5. KPI
- Tỷ lệ OCR tăng ≥ 12–18%
- Ảnh xấu cấp độ 2 → xử lý được 70%

## 6. Module phụ trách
- Minh V10 → chẩn đoán
- Tuệ V10 → sửa ảnh


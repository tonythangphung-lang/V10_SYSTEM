# TASKLOADER 02 — CROP ENGINE
                TaskLoader 02 — CROP ENGINE (V10 CHÍNH hỗ trợ V10 MINH)
# Vai trò: Phân tách vùng đề – vùng bài làm

## 1. Mục tiêu
- Chia ảnh thành từng khu vực có cấu trúc:
  Đề bài / Lời giải / Ghi chú
- Chuẩn hóa lại để LineSeg dễ làm.

## 2. Input
- JSON OCR + ảnh gốc

## 3. Output
- File JSON “map vùng”
- Các ảnh crop riêng từng vùng

## 4. Quy trình xử lý
- Detect block bằng morphological ops
- Loại nền, loại khung tập
- Tách đề bài (dựa pattern: “Bài 1”, “BT1”, “Câu 1”)
- Tách vùng lời giải (tập hợp text density)

## 5. Kiểm thử
- 10 mẫu mix: giấy kẻ, giấy trắng, vở ô ly

## 6. Tiêu chuẩn
- Không sai lệch > 5% vị trí thật


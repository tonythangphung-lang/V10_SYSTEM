# TASKLOADER 03 — LINE SEGMENTATION (V7.7)
# Vai trò: V10 MINH
(đã được Kaito tối ưu lại hoàn chỉnh)
## 1. Mục tiêu
- Tách dòng CHẮC – ỔN ĐỊNH
- Tách khối biểu thức
- Gom nhóm logic cho Reasoning

## 2. Input
- Ảnh crop từ Task 02
- JSON OCR từ Task 01

## 3. Output
- JSON cấu trúc:
  {
     "steps": [
        {
          "id": 1,
          "bbox": [...],
          "latex": "...",
          "raw": "...",
          "confidence": 0.8
        },
        ...
     ]
  }

## 4. Thuật toán (V7.7 – Chính–Phụ)
### 4.1 Nhánh chính (từ V7.6)
- Projection profile
- Distance clustering
- Stroke pattern detection

### 4.2 Nhánh phụ (từ V9.1)
- Adaptive merging
- Formula-aware grouping
- Anti-drift (chữ nghiêng / lệch)

### 4.3 Hợp nhất thành V7.7
- Voting ensemble (3 tầng)
- Conflict resolver
- Stability guarantee (min variance)

## 5. Kiểm thử
- 20 ảnh thật
- Mức chính xác mong muốn ≥ 75% ngay giai đoạn đầu

## 6. Tiêu chuẩn V10 Minh
- Ưu tiên ổn định > thông minh


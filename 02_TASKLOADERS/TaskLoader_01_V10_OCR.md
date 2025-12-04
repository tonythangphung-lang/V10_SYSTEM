# TASKLOADER 01 — OCR ENGINE
# Vai trò: V10 CHÍNH

## 1. Mục tiêu
- Nhận diện chữ viết tay, chữ in, ký hiệu toán học từ ảnh thật.
- Chuẩn hóa output thành JSON có bounding-box.
- Kiểm soát nhiễu: bóng mờ, chụp nghiêng, giấy cũ.

## 2. Input
- Ảnh JPG/PNG từ điện thoại, Zalo, độ phân giải 500–1500px.

## 3. Output
- Tệp JSON:
  {
     "lines": [
         {"id": 1, "bbox": [...], "text_raw": "..."},
         ...
     ],
     "quality": "good / blur / warning"
  }

## 4. Quy trình xử lý
### 4.1 Preprocessing
- White balance  
- Resize về 1024  
- Gaussian blur adaptive  
- Adaptive threshold

### 4.2 Text Detection
- EAST hoặc CRAFT (zero-cost bản nhẹ)
- Tách block: đề – lời giải – vùng rác

### 4.3 HWR – Handwriting Recognition
- Rule-based + LM light-weight (Zero-cost)
- Tách rời chữ số / ký hiệu toán

### 4.4 Error Recovery
- Nếu chữ nghi ngờ: gắn tag `"uncertain": true`
- Xuất 2 phương án nếu ký tự mơ hồ

---

## 5. Kiểm thử (10 case)
- 2 ảnh đẹp
- 2 ảnh xấu
- 2 ảnh nghiêng
- 2 ảnh có gạch xóa
- 2 ảnh nhiều ký hiệu toán

## 6. Tiêu chuẩn V10 Chính
- Chính xác ≥ 80% với ảnh đẹp
- Luôn trung thực, không tự “bịa chữ”


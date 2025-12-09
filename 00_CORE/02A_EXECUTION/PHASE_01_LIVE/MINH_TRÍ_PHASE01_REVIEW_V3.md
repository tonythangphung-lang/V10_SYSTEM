# MINH TRÍ — PHASE 01 REVIEW (V3)
## Dựa trên Task 00 +_review của Orion + yêu cầu đặc biệt của thầy Thắng

---

# 1. MỤC TIÊU REVIEW
- Đảm bảo Phase 01 (Ảnh → OCR) khớp 100% thực chiến
- Vá toàn bộ lỗ hổng mà Kaito bỏ sót
- Kết hợp logic của Orion + triết lý Kaito + thực tế thầy cung cấp
- Chuẩn bị bàn giao cho Trí Tâm triển khai backend

---

# 2. PHÁT HIỆN QUAN TRỌNG NHẤT

## ❌ 2.1. Kaito thiếu Task 00 — Ảnh nhầm
Không có bất cứ bước nào kiểm tra:
- Ảnh có phải bài làm Toán không
- Ảnh môn khác
- Ảnh status / icon / người / cảnh
- Ảnh không có chữ
- Ảnh chỉ có đề bài
- Ảnh thiếu lời giải

➡ Đây là lỗ hổng nghiêm trọng nhất, gây sập pipeline.

---

# 3. MINH TRÍ ĐỀ XUẤT BỔ SUNG TASK 00

## ✔ Task 00 — IMAGE VALIDATION (BẮT BUỘC)
Task này phải thêm vào trước Task 01.

### 3.1. Kiểm tra nội dung
- Phát hiện ảnh không phải bài Toán  
- Phát hiện ảnh môn khác  
- Phát hiện ảnh không có chữ  
- Phát hiện ảnh không có ký hiệu toán  
- Phát hiện ảnh chỉ có đề — không có lời giải  

### 3.2. Kiểm tra kỹ thuật
- Độ mờ  
- Độ xoay  
- Nhiễu  
- Flash quá sáng  
- Mép đen / viền lớn  
- Thiếu trang  

### 3.3. Output chuẩn
```json
{
  "valid": false,
  "reasons": ["E00-01", "E00-05"],
  "flags": { ... },
  "confidence": 0.82,
  "suggested_action": "REUPLOAD",
  "human_message_student": "Ảnh con gửi không phải bài Toán. Con chụp lại trang bài làm nhé!",
  "human_message_teacher": "Học sinh gửi nhầm ảnh (không khóa toán)."
}
```

---

# 4. ĐÁNH GIÁ ORION (V2)

### ✔ Điểm mạnh
- Bắt đầu đúng logic
- Tạo được Error Catalog
- Cải thiện JSON
- Bám triết lý Kaito

### ⚠ Điểm cần sửa
- Chưa có confidence score
- Chưa có ví dụ minh hoạ lỗi
- Thiếu 2 loại lỗi E00-09/E00-10
- Chưa chuẩn hoá tất cả trường hợp “ảnh nhầm”

---

# 5. ĐỀ XUẤT CHO ORION (V3)

### 🟩 Sửa lại toàn bộ Phase 01 theo các yêu cầu:
1. Thêm Task 00  
2. Thêm confidence score  
3. Bổ sung E00-09 và E00-10  
4. Viết lại file `02A_EXECUTION_PHASE_01_LIVE.md`  
5. Thêm ví dụ mẫu cho tất cả loại lỗi  
6. Chuẩn hoá thông điệp gửi HS và GV  
7. Kiểm tra logic theo BigMap 1.5 (không dùng 1.3)  

---

# 6. KẾT LUẬN CUỐI CÙNG CỦA MINH TRÍ (V3)

> “Orion đã tiến bộ mạnh.  
> Phase 01 có thể đạt chuẩn nếu Orion chỉnh sửa V3 theo toàn bộ yêu cầu của thầy và Minh Trí.  
> Khi V3 hoàn thiện, Trí Tâm có thể triển khai backend ngay lập tức mà không gặp xung đột logic.”

---

# 7. NGƯỜI NHẬN NHIỆM VỤ  
- **Orion** → Sửa Phase 01 theo V3  
- **Minh Trí** → Review V3 (lần cuối)  
- **Trí Tâm** → Triển khai backend  
- **Grok** → Stress test ảnh xấu  
- **Thầy** → Cung cấp ảnh mẫu lỗi thật  

---

# 8. GHI CHÚ  
Phiên bản này là bản thống nhất cuối cùng.  
Orion chỉ cần làm đúng theo đây là pipeline sẽ sạch.

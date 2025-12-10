# MASTER_PHASE01_ORION_SPEC_FINAL
**Version:** 1.0  
**Owner:** Orion  
**Purpose:** Định nghĩa TẤT CẢ kiến trúc Phase 01 – không mơ hồ, không suy đoán.  
**Audience:** Trí Tâm V10 (Coding), Grok (Benchmark), Minh Trí (Review), Orion (Architect).

---

# 1. MỤC TIÊU PHASE 01 (FOUNDATION LAYER)

1. Chuẩn hóa luồng xử lý ảnh → OCR → Crop → Formula → Reasoning → Đánh giá.
2. Đảm bảo output của mỗi Task có thể chạy độc lập và ghép chuỗi.
3. Tạo “xương sống hệ thống” để Phase 02–03 có thể mở rộng không phá vỡ kiến trúc.

---

# 2. PIPELINE CHÍNH THỨC (KHÔNG ĐƯỢC THAY ĐỔI)

**Task 00 → Task 01 → Task 02 → Task 03 → Task 04 → Task 05 → Task 06 → END**

Mọi pipeline khác → **KHÔNG hợp lệ**.

---

# 3. ĐỊNH NGHĨA NHIỆM VỤ TỪNG TASK

---

## ## Task 00 — Image Validation  
- Kiểm tra ảnh hợp lệ.  
- Bắt tất cả lỗi đầu vào để bảo vệ hệ thống.  
- Quyết định: `REUPLOAD`, `FORWARD`, hoặc `CONTINUE_WITH_WARNING`.  

---

## ## Task 01 — OCR Engine  
- Tách văn bản theo block, line, token.  
- Giữ nguyên chữ HS viết.  
- Phân tích confidence để phát hiện lỗi sớm.  

---

## ## Task 02 — Crop Engine  
- Xác định vùng đề bài và lời giải.  
- Chuẩn hóa tọa độ.  
- Trả về input chuẩn cho Task 03.  

---

## ## Task 03 — Line Segmentation  
- Phát hiện từng dòng HS viết.  
- Chuẩn hóa bounding box.  

---

## ## Task 04 — Formula Parsing  
- Tách biểu thức toán.  
- Phân loại token.  
- Tạo math-tree chuẩn.  

---

## ## Task 05 — Reasoning Engine  
- Diễn giải quá trình học sinh làm bài.  
- Sinh các bước suy luận.  

---

## ## Task 06 — Assessment Engine  
- Chấm điểm cuối.  
- Trả về đánh giá và feedback.

---

# 4. NON-NEGOTIABLE RULES (CẤM THAY ĐỔI)

1. Không được thay đổi pipeline.  
2. Không được đổi key JSON.  
3. Không được giảm cấp độ chi tiết của Task 01.  
4. Không được lược bỏ trường bắt buộc trong output.  
5. Không được nhảy cóc task.  

---

# 5. RANH GIỚI TRÁCH NHIỆM

- **Phase 01**: Xử lý ảnh và chấm tự động 1 bài.  
- **Phase 02**: Dashboard + thống kê + hệ thống lớp học.  
- **Phase 03**: Luyện tập – gamification.  

Không được lấy logic Phase 02/03 nhét vào Phase 01.

---

# 6. MÔ HÌNH TƯ TƯỞNG ORION (FOUNDATIONAL PHILOSOPHY)

1. **Minimize Ambiguity** – Không để người code phải đoán.  
2. **Predictable Output** – Luôn biết bước tiếp theo.  
3. **Fail Fast** – Phát hiện lỗi ngay từ Task đầu.  
4. **Scalable Micro-Pipeline** – Mỗi Task độc lập nhưng liên kết mạnh.  

---

# 7. KPI BẮT BUỘC

| Task | KPI chính | Ngưỡng |
|------|-----------|--------|
| 00 | Sai ảnh giảm 95% | ≥ 0.95 |
| 01 | OCR quality_score | ≥ 0.80 |
| 02 | Crop chính xác | ≥ 0.90 |
| 03 | Sai dòng | ≤ 1% |
| 04 | Parse đúng | ≥ 0.95 |
| 05 | Reasoning đúng | ≥ 0.90 |
| 06 | Đánh giá đúng | ≥ 0.97 |

---

# 8. NOTES

- Tất cả tài liệu Phase 01 phải dựa theo file này.  
- Mọi điều chỉnh tương lai cần được Orion và Thầy phê duyệt.

---

# 🔥 KẾT LUẬN  
Đây là **Master Spec** của Phase 01.  
TẤT CẢ AI phải tuân theo — không ai được quyền tự ý thay đổi.


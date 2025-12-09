# PHASE 03 — ORION SELF-REVIEW
## (TEACHER SYSTEM — Task 21–35)

## 1. MỤC TIÊU PHASE 03
- Đưa V10 lên chuẩn **Giáo viên**:
  - Benchmark 100 ảnh.
  - Học từ lỗi (Error Learning V2).
  - Data Lake có cấu trúc.
  - Teacher Report nhìn được.
  - Adaptive Difficulty & Confidence.

---

## 2. ĐIỂM MẠNH ORION ĐÃ LÀM ĐƯỢC
1. Định nghĩa rõ:
   - `V10_CURRICULUM_MAP.md`
   - `V10_DATA_LAKE_SCHEMA.md`
   - `V10_CONFIDENCE_MODEL.md`
   - `V10_TEACHER_REPORT_TEMPLATE.md`
   - `V10_DIFFICULTY_SCALER_RULES.md`
2. Phase 03 gắn rõ với:
   - Benchmark 100 images.
   - Data Lake phục vụ dài hạn.
3. Teacher Report được tách:
   - summary
   - key errors
   - strengths
   - weaknesses
   - recommendations

---

## 3. ĐIỂM YẾU & LỖ HỔNG

### (1) CHƯA CÓ “TEACHER UX FLOW” CỤ THỂ
- Hiện mô tả Teacher System vẫn ở mức kỹ thuật:
  - Data Lake, Report JSON, Confidence…
- Thiếu:
  - Flow “giáo viên dùng V10 trong 1 buổi chấm bài thật”:
    - Nhận ảnh từ đâu
    - Mở dashboard thế nào
    - Xem report ra sao
    - Chỉnh sửa được chỗ nào.

**Cần sửa:**
- Tạo thêm file:
  - `V10_TEACHER_USER_FLOW.md`:
    - Kịch bản: giáo viên truyền thống / giáo viên trung tâm.
    - Các bước click / xem / chỉnh / export.

---

### (2) CURRICULUM MAP CHƯA GẮN VỚI CHƯƠNG TRÌNH VN CỤ THỂ
- Hiện CURRICULUM_MAP mới là khung 10 chủ đề.
- Thiếu:
  - mapping với:
    - Lớp 6–9
    - Chuẩn kiến thức của SGK VN
- Thực chiến:
  - Giáo viên sẽ hỏi: “Lỗi này thuộc bài nào, chương nào?”

**Cần sửa:**
- Gợi ý:
  - `CURRICULUM_VN_GRADES_EXTENSION.md` (có thể để 02B xử lý).
- Trong Phase 03, chỉ cần:
  - Ghi rõ mở hook cho 02B.

---

### (3) DATA LAKE ĐANG THIÊN VỀ KỸ THUẬT, ÍT SƯ PHẠM
- Schema tốt, nhưng:
  - chưa nói rõ cách giáo viên/trường dùng Data Lake để:
    - nghiên cứu
    - cải tiến chương trình
    - cá nhân hóa dạy học.

**Cần sửa:**
- Bổ sung 1 mục:
  - “Use Cases sư phạm của Data Lake”.

---

### (4) CHƯA NÊU RÕ CÁCH BẢO VỆ DỮ LIỆU GIÁO VIÊN & HỌC SINH
- Đề cập sơ lược, nhưng Phase 03 là nơi Data Lake & báo cáo bắt đầu dùng dữ liệu thật.
- Cần:
  - rule an toàn:
    - ẩn danh hóa
    - mã hóa
    - thời hạn lưu.

---

## 4. KẾ HOẠCH PHASE 03 (V2)
1. Thêm `V10_TEACHER_USER_FLOW.md`.
2. Ghi rõ hook cho mapping chương trình VN (02B).
3. Bổ sung phần “Use Cases sư phạm của Data Lake”.
4. Thêm đoạn ngắn về bảo vệ dữ liệu trong README Phase 03.

---

## 5. GHI CHÚ GỬI MINH TRÍ
- Nhờ Minh Trí:
  - Đối chiếu với nhu cầu GV thật:
    - Còn “lỗ hổng UX” nào?
  - góp ý thêm cách tổ chức Data Lake để sau dễ làm 02B & 02C.

# PHASE 01 — DELIVERY PACKAGE (TRÍ TÂM)
Gói bàn giao chính thức gồm 7 TaskLoader nền tảng cho Pipeline V10.

---

# TaskLoader_00 — V10_IMAGE_VALIDATION
## 1. Header
Mục tiêu kiểm tra ảnh trước khi vào OCR.

## 2. Purpose
Xác thực ảnh hợp lệ, giảm lỗi toàn pipeline.

## 3. Scope
Áp dụng cho mọi ảnh học sinh upload.

## 4. Input
(Trí Tâm điền)

## 5. Output
(Trí Tâm điền)

## 6. Logic
(Trí Tâm điền chi tiết theo 10 tiêu chí hệ thống)

## 7. Workflow
(Trí Tâm điền)

## 8. KPI
(Trí Tâm điền)

## 9. Responsible
(Trí Tâm điền ai xử lý bước này trong hệ thống)

## 10. Notes
(Trí Tâm điền edge cases phát hiện được)

---

# TaskLoader_01 — V10_OCR
## 1. Header
Nhận dạng ký tự & công thức từ ảnh.

## 2. Purpose
Chuyển ảnh thành text để xử lý.

## 3. Scope
Ảnh Toán cấp 2–3.

## 4. Input
(Điền)

## 5. Output
(Điền)

## 6. Logic
(Điền)

## 7. Workflow
(Điền)

## 8. KPI
Accuracy ký tự ≥ 85%.

## 9. Responsible
(Điền)

## 10. Notes
(Điền)

---

# TaskLoader_02 — V10_CROP
## 1. Header
Tách bài toán – lời giải – hình vẽ.

## 2. Purpose
Tạo vùng input chuẩn cho LINESEG.

## 3. Scope
Ảnh nhiều chữ, nhiều dòng.

---

# TaskLoader_03 — V10_LINE_SEGMENTATION
## 1. Header
Cắt dòng bài làm.

## 2. Purpose
Tách từng dòng để đánh giá.

## 3. Scope
Ảnh có chữ nhiều, góc nghiêng nhẹ.

---

# TaskLoader_04 — V10_FORMULA_ENGINE
## 1. Header
Trích xuất công thức sạch.

## 2. Purpose
Chuẩn hóa biểu thức.

## 3. Scope
Các dạng toán cơ bản.

---

# TaskLoader_05 — V10_REASONING_ENGINE
## 1. Header
Nhận diện sai – đúng theo từng bước.

## 2. Purpose
Phân tích lỗi tư duy.

## 3. Scope
Bài toán từ đơn giản → đa bước.

---

# TaskLoader_06 — V10_ASSESSMENT_ENGINE
## 1. Header
Đánh giá: Đúng / Sai / Một phần.

## 2. Purpose
Tạo đầu ra cho UI giáo viên & học sinh.

## 3. Scope
Các dạng Toán THCS.

---

# Checklist bàn giao Phase 01 (Trí Tâm cần đảm bảo)
- [ ] Đủ 7 TaskLoader.
- [ ] Task 00 & 01 viết đầy đủ 10 mục.
- [ ] Task 02–06 có 3 mục chuẩn: Header – Purpose – Scope.
- [ ] Không sai format JSON.
- [ ] Không lẫn Markdown vào JSON.
- [ ] Trình bày đúng chuẩn STYLE_GUIDE.
- [ ] Đã tự review lại theo SELF_REVIEW_TEMPLATE.

---

# Ghi chú cuối
Sau khi nộp file **PHASE01_TRITAM_DELIVERY.md**, toàn bộ logic Phase 01 sẽ được:

1. Orion → Merge & unify logic thành bản MASTER.  
2. Minh Trí → Review kỹ thuật vòng 2.  
3. Trí Tâm 2 (coding) → Chuyển sang code Python.  


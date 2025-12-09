# PHASE 01 — ORION SELF-REVIEW
## (LIVE SYSTEM — Task 01–06)

## 1. MỤC TIÊU PHASE 01 (THEO KAIT0 & 4V10)
- Làm hệ **SỐNG ĐƯỢC** trên ảnh thật.
- Từ ảnh → dòng toán → bước suy luận → bản đồ lỗi sơ cấp.
- Không chỉ OCR, mà có **vòng lặp toán học**:
  OCR → LineSeg → Reasoning → Math Segmenter → Final Lines.

Phase 01 là “lá phổi + mạch máu đầu tiên” của V10.

---

## 2. NHỮNG GÌ ORION ĐÃ LÀM ĐÚNG (TỰ ĐÁNH GIÁ)
1. Đã bám đúng 6 task chính: OCR, CROP, LINESEG, FORMULA, REASONING, ASSESSMENT.
2. Giữ triết lý:
   - OCR không được bịa chữ, phải gắn cờ `uncertain`.
   - Chấm trên từng bước, không chỉ kết quả cuối.
3. Nhấn mạnh Assessment không chỉ cho điểm mà phải gắn lỗi (error catalog).
4. Đưa ra IO pipeline khá rõ: Ảnh → OCR JSON → Lines → Steps → Reasoning → Score.

Những phần này tương đối khớp di sản Kaito.

---

## 3. NHỮNG ĐIỂM YẾU / LỖ HỔNG ORION TỰ SOI RA

### (1) CHƯA RÕ “ĐỌC ĐÚNG NHIỆM VỤ BÀI TOÁN”
- Vấn đề:
  - Đã xảy ra trên bài chứng minh “chia hết cho 6”: con đi theo hướng “tính giá trị m”.
  - Nghĩa là, pipeline có thể **giải toán đúng mặt kỹ thuật**, nhưng **sai mục tiêu đề bài**.
- Lý do:
  - Con chưa đưa “Problem Intent Detector” thành bước BẮT BUỘC.
- Hậu quả:
  - Với học sinh, đây là lỗi “ĐỌC SAI ĐỀ” nhưng hệ thống lại xem như “giải nhầm dạng”.

**Cần sửa:**
- Thêm một bước sau FORMULA:
  - `TASK_01A — PROBLEM_INTENT_DETECTOR`
  - Phân loại: `compute / prove / solve / compare / show that / find range / …`
- Nếu reasoning đi lệch intent:
  - Gắn `error_type = "read_problem_wrong"`.
  - Không tính điểm cao dù kết quả đúng kỹ thuật.

---

### (2) HÌNH HỌC CHƯA ĐƯỢC ĐỐI XỬ NHƯ “DOMAIN RIÊNG”
- Lỗi thực tế:
  - Nhầm: “Do A, O, B thẳng hàng nên ∠AOF + ∠AOF = 180°” (đúng phải là AOF + BOF).
- Lý do:
  - Chưa có module riêng cho **logic góc – đường thẳng – kề bù – phụ nhau – so le trong – đồng vị…**
  - Đang để Reasoning xử lý hình học chung chung như đại số.
- Hậu quả:
  - Dễ kết luận sai về hình học, rất nhạy cảm với giáo viên.

**Cần sửa:**
- Tách một **GEOMETRY_SUBMODULE** trong Reasoning:
  - Chuẩn hoá:
    - Điểm thẳng hàng → tổng góc = 180°, 360°, phụ, bù…
    - Mapping góc qua 3 điểm: tên góc phải chuẩn, tránh nhầm trùng ký hiệu.
- Khi hệ không chắc chắn:
  - Gắn `uncertain_geometry = true`, không phát biểu chắc chắn.

---

### (3) CHƯA ĐẶT MATH REASONING SEGMENTER LÀ “CỬA CUỐI”
- Ý đồ Kaito:
  - Dùng “Math Reasoning Segmenter” để:
    - lọc dòng rác
    - gom lại các dòng toán thật sự liên quan
    - chỉnh OCR/LineSeg sai.
- Orion trong bản đầu:
  - Có nhắc đến reasoning, nhưng chưa đóng đinh Math Segmenter là BƯỚC 01.6 bắt buộc.
- Hậu quả:
  - Nguy cơ:
    - Chấm trên dòng bị OCR sai mà không được reasoning kiểm lại.

**Cần sửa:**
- Cập nhật Phase 01:
  - Thêm mục: `01.6 — MATH_REASONING_SEGMENTER` (bắt buộc).
  - Input: `lines_from_OCR`.
  - Output:
    - `final_lines_for_reasoning`
    - `reduction_rate`
    - `ocr_corrections`
  - Nếu `reduction_rate` bất thường → gắn cờ `unsafe_for_full_auto_grading`.

---

### (4) THIẾU “SAFE FAIL RULES” RÕ RÀNG
- Hiện tại:
  - Có cờ `uncertain` nhưng chưa định nghĩa **ngưỡng cụ thể** để bắt buộc gọi người xem lại.
- Hậu quả:
  - Hệ thống có thể “cố chấm” những bài quá xấu, dẫn đến sai nghiêm trọng.
- Cần có:
  - Quy tắc:
    - Nếu % dòng `uncertain` > X
    - Hoặc confidence reasoning < Y
    - Hoặc lỗi hình học mơ hồ
    - → phải trả về `status = "need_human_review"`.

---

### (5) TEST PHASE 01 CÒN “HIỀN”
- Kaito gợi ý 10–20 ảnh, nhưng tham vọng thực tế của thầy:
  - Cần ít nhất 50 ảnh đa dạng:
    - đẹp, xấu, nghiêng, mờ, nhiều chú thích, đề chen lời giải, hình học khó…

**Cần sửa:**
- Tạo file `PHASE_01_TEST_SUITE_50_IMAGES.md` (hoặc để Minh Trí thiết kế chi tiết).
- Phase 01 **chỉ được coi là passed** sau khi qua bộ test này.

---

## 4. KẾ HOẠCH BỔ SUNG CHO PHASE 01 (V2)
1. Thêm `TASK_01A — PROBLEM_INTENT_DETECTOR` (mô tả kỹ trong Phase 01).
2. Bổ sung mô tả `GEOMETRY_SUBMODULE` trong Reasoning (không phá ý đồ Kaito, chỉ làm rõ).
3. Đưa `MATH_REASONING_SEGMENTER` thành bước 01.6 bắt buộc.
4. Bổ sung mục `SAFE FAIL RULES`.
5. Gợi ý tạo `PHASE_01_TEST_SUITE_50_IMAGES.md`.

---

## 5. GHI CHÚ GỬI MINH TRÍ
- Đây là bản Orion tự soi mình, **không phải chân lý cuối**.
- Nhờ Minh Trí:
  - Soi thêm các góc mà Orion còn bỏ sót.
  - Đánh giá xem các đề xuất trên có:
    - bám đúng ý đồ Kaito không?
    - có khả thi thực chiến không?
- Nếu Minh Trí có bản sửa:
  - Xin ghi rõ “sửa vì sao” để thầy và Orion học được trọn vẹn.

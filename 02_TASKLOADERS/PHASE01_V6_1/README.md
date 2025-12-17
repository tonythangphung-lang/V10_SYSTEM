# PHASE01_V6.1 — Pipeline Overview (Single Source of Truth)

## Mục tiêu
Phase01_V6.1 xử lý đại trà 80–90% ảnh bài làm (giá rẻ, ổn định).
Case khó/không chắc → chuyển tuyến 4V10 (expert reasoning).

---

## Luồng xử lý 5 bước (1→5)

### 1) INTAKE (Quality Gate)
- Module: `intake/image_quality_gate.py`
- Hàm: `check_image_quality(image_path)`
- Mục tiêu: phát hiện ảnh quá tệ (mờ, rung, tối, cắt mất nội dung...) để tránh xử lý rác.

### 2) OCR (Read)
- Module: `ocr/ocr_engine.py`
- Hàm: `run_ocr(image_path)`
- Mục tiêu: ảnh → text + confidence (độ tự tin OCR).

### 3) INVARIANTS (Sanity Check)
- Module: `invariants/invariant_check.py`
- Hàm: `check_invariants(ocr_result)`
- Mục tiêu: kiểm tra điều kiện tối thiểu (bất biến) trước khi chấm/giải.
- Output thường là các cờ như:
  - `content_preserved`
  - `step_consistency`
  - `pedagogy_minimum`

### 4) JUDGEMENT (Decision)
- Module: `judgement/judgement_engine.py`
- Hàm: `judge(radar, invariants)`
- Mục tiêu: trả về phán quyết:
  - `OK` / `UNCERTAIN` / `REJECT` (tùy policy)

### 5) ROUTING (Dispatch)
- Module: `routing/routing_logic.py`
- Hàm: `route_case(judgement, radar)`
- Mục tiêu: quyết định chuyển 4V10 hay không:
  - `to_4v10: true/false`
  - `reason: "..."`
  
---

## Chạy thử pipeline (dev)
File chính: `main.py`

Ví dụ:
- `run_pipeline("sample_images/IMG_001.jpg")`

Gợi ý: chạy lần lượt 10 ảnh để đo lường Phase01.

---

## Artifacts (sản phẩm sinh ra sau mỗi lần chạy)

### A) Output kết quả
- File: `output/output_result.json`
- Mục đích: xem nhanh kết luận cuối (trace_id, judgement, routing...).

### B) Production Log (đo lường thật)
- File: `logging/production_log.json`
- Mục đích: lưu hồ sơ chạy để thống kê:
  - % OK / UNCERTAIN / REJECT
  - % phải gọi 4V10
  - top lỗi thường gặp
  - cost/ảnh (giai đoạn sau)

Lưu ý: Upload ảnh lên GitHub KHÔNG tự sinh log.
Log chỉ sinh khi pipeline thật chạy qua `log_production(...)`.

---

## Thư mục sample_images
- Vị trí: `V10_SYSTEM/sample_images/`
- Chứa ảnh test thật (được đặt tên IMG_001.jpg ... IMG_010.jpg).

---

## Quy ước vai trò
- Chủ dự án & quyết định cuối: Thầy Phùng Quyết Thắng
- Chỉ huy thi công Phase01: Trí Tâm V15
- Giám sát/kiểm định: Minh Trí (V1/V2/V3) — không ra lệnh

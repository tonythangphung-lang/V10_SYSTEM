# 📄 08_PHASE01_ERROR_MAP_V1_FULL.md

Version: 1.0

Module: Phase01 Error Map

Owner: error_management_team

Status: FINAL

# 1. PURPOSE

Tài liệu này định nghĩa hệ thống mã lỗi (error_code) của Phase01:

Tổ chức mã lỗi theo Task00 → Task06

Cho biết nguyên nhân (cause)

Hành vi mong đợi (expected behavior)

Liên kết với Risk Matrix và Test Kit

Dùng thống nhất trong Orchestrator

# 2. ERROR CODE DESIGN

Mỗi mã lỗi có cấu trúc:

E[Task][Index]


Trong đó:

Task = 00–06

Index = 01–99

Ví dụ: E03-01 = lỗi segmentation ở Task03

Tôn chỉ thiết kế:

Mỗi lỗi phải thuộc duy nhất một task

Không trùng mã

Không mô tả mơ hồ

Không chứa placeholder

# 3. GLOBAL STRUCTURE

Một entry trong Error Map có dạng:
```json
{
  "error_code": "E03-01",
  "task": "task03_line_segmentation",
  "severity": "high",
  "description": "Segmentation failed: no lines detected.",
  "root_cause": "Không tìm thấy dòng do ảnh mờ hoặc crop sai.",
  "expected_behavior": "Orchestrator retry 1 lần; nếu tiếp tục fail → dừng pipeline.",
  "human_review_flag": true
}
```
# 4. ERROR MAP — FULL LIST

Dưới đây là toàn bộ lỗi chuẩn của Phase01.

# 5. TASK00 — IMAGE QUALITY ERRORS
E00-01 — Image too dark
```json
{
  "error_code": "E00-01",
  "task": "task00_image_quality_gate",
  "severity": "critical",
  "description": "Ảnh quá tối, không đủ chi tiết để xử lý.",
  "root_cause": "brightness_score < 0.3",
  "expected_behavior": "Fail-fast; không chạy OCR.",
  "human_review_flag": false
}
```
E00-02 — Image too skewed
```json
{
  "error_code": "E00-02",
  "task": "task00_image_quality_gate",
  "severity": "high",
  "description": "Ảnh nghiêng quá mức gây crop sai.",
  "root_cause": "orientation > 30.0",
  "expected_behavior": "Reject ảnh; không retry.",
  "human_review_flag": false
}
```
E00-03 — Image too blurry
```json
{
  "error_code": "E00-03",
  "task": "task00_image_quality_gate",
  "severity": "critical",
  "description": "Ảnh bị mờ nặng, OCR không thể nhận dạng.",
  "root_cause": "quality_score < 0.3",
  "expected_behavior": "Fail-fast.",
  "human_review_flag": false
}
```
E00-04 — Content too small
```json
{
  "error_code": "E00-04",
  "task": "task00_image_quality_gate",
  "severity": "critical",
  "description": "Bài quá nhỏ trong ảnh, không thể crop.",
  "root_cause": "content_fill_ratio < 0.2",
  "expected_behavior": "Fail-fast.",
  "human_review_flag": false
}
```
# 6. TASK01 — OCR ERRORS
E01-01 — OCR empty output
```json
{
  "error_code": "E01-01",
  "task": "task01_ocr",
  "severity": "high",
  "description": "OCR trả về không có text.",
  "root_cause": "engine không nhận dạng được ký tự.",
  "expected_behavior": "Retry 1 lần; nếu tiếp tục fail → dừng.",
  "human_review_flag": true
}
```
E01-02 — OCR timeout
```json
{
  "error_code": "E01-02",
  "task": "task01_ocr",
  "severity": "high",
  "description": "OCR mất quá nhiều thời gian.",
  "root_cause": "tải hệ thống cao hoặc ảnh quá phức tạp.",
  "expected_behavior": "Retry 1 lần; nếu tiếp tục fail → dừng pipeline.",
  "human_review_flag": true
}
```
E01-03 — OCR noise too high
```json
{
  "error_code": "E01-03",
  "task": "task01_ocr",
  "severity": "medium",
  "description": "Nhiễu cao làm text dễ sai.",
  "root_cause": "raw_text chứa ký tự không hợp lệ.",
  "expected_behavior": "Tiếp tục; downstream xử lý.",
  "human_review_flag": false
}
```
# 7. TASK02 — REGION DETECTION ERRORS
E02-01 — No region detected
```json
{
  "error_code": "E02-01",
  "task": "task02_region_detection",
  "severity": "high",
  "description": "Không tìm thấy bất kỳ vùng bài làm nào.",
  "root_cause": "region model trả regions = []",
  "expected_behavior": "Dừng pipeline; không retry.",
  "human_review_flag": true
}
```
E02-02 — Region misaligned
```json
{
  "error_code": "E02-02",
  "task": "task02_region_detection",
  "severity": "medium",
  "description": "crop box lệch quá nhiều.",
  "root_cause": "sai detection hoặc ảnh nghiêng.",
  "expected_behavior": "Tiếp tục nhưng downstream có thể sai.",
  "human_review_flag": false
}
```
# 8. TASK03 — LINE SEGMENTATION ERRORS
E03-01 — No lines detected
```json
{
  "error_code": "E03-01",
  "task": "task03_line_segmentation",
  "severity": "high",
  "description": "Không phát hiện dòng.",
  "root_cause": "crop không chuẩn hoặc OCR quá yếu.",
  "expected_behavior": "Retry 1 lần; nếu fail → dừng.",
  "human_review_flag": true
}
```
E03-02 — Line order inconsistent
```json
{
  "error_code": "E03-02",
  "task": "task03_line_segmentation",
  "severity": "medium",
  "description": "Thứ tự dòng không đúng thứ tự logic.",
  "root_cause": "phân đoạn không đúng theo chiều dọc.",
  "expected_behavior": "Tiếp tục; warning.",
  "human_review_flag": false
}
```
# 9. TASK04 — FORMULA PARSING ERRORS
E04-01 — Cannot parse formula
```json
{
  "error_code": "E04-01",
  "task": "task04_formula_parsing",
  "severity": "high",
  "description": "Không parse được công thức.",
  "root_cause": "latex không hợp lệ hoặc AST rỗng.",
  "expected_behavior": "Retry 1 lần; nếu fail → dừng.",
  "human_review_flag": true
}
```
E04-02 — AST invalid
```json
{
  "error_code": "E04-02",
  "task": "task04_formula_parsing",
  "severity": "medium",
  "description": "Cây cú pháp không đúng chuẩn.",
  "root_cause": "formula không khớp text.",
  "expected_behavior": "Tiếp tục; downstream có thể thiếu dữ liệu.",
  "human_review_flag": false
}
```
# 10. TASK05 — REASONING ERRORS
E05-01 — reasoning chain empty
```json
{
  "error_code": "E05-01",
  "task": "task05_reasoning_parsing",
  "severity": "medium",
  "description": "Không tạo được bước lập luận.",
  "root_cause": "line segmentation sai hoặc thiếu.",
  "expected_behavior": "Tiếp tục (vì packet vẫn có formula).",
  "human_review_flag": false
}
```
# 11. TASK06 — ASSESSMENT PACKET ERRORS
E06-01 — insufficient packet data
```json
{
  "error_code": "E06-01",
  "task": "task06_assessment_packet_builder",
  "severity": "high",
  "description": "Thiếu dữ liệu quan trọng để tạo packet.",
  "root_cause": "normalized_formula hoặc steps rỗng.",
  "expected_behavior": "Dừng pipeline.",
  "human_review_flag": true
}
```
# 12. ERROR LOOKUP TABLE (TOP-LEVEL)

Bảng ánh xạ dùng cho UI + Orchestrator:

error_code	message
E00-01	Image too dark
E00-02	Image too skewed
E00-03	Image too blurry
E00-04	Content too small
E01-01	OCR empty output
E01-02	OCR timeout
E01-03	OCR noise too high
E02-01	No region detected
E02-02	Region misaligned
E03-01	No lines detected
E03-02	Line order inconsistent
E04-01	Cannot parse formula
E04-02	Invalid AST structure
E05-01	Reasoning chain empty
E06-01	Packet incomplete
# 13. NOTES

Đây là file tham chiếu trung tâm cho Phase01.

Mọi file khác (Orchestrator, Test Kit, Risk Matrix…) đều dựa trên Error Map này.

Không sửa error_code tùy tiện vì sẽ phá pipeline.

Khi ML hoặc QA phát hiện lỗi mới → thêm mã mới theo format chuẩn.

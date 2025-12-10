# 📄 06_PHASE01_RISK_MATRIX_V1_FULL.md

Version: 1.0
Module: Phase01 Risk Analysis
Owner: risk_management_team
Status: FINAL

# 1. PURPOSE

Tài liệu này xác định:

Các rủi ro chính trong Phase 01

Mức độ nghiêm trọng (severity)

Khả năng xảy ra (probability)

Ảnh hưởng lên pipeline (impact)

Response Strategy: retry / stop / human review

Đây là chuẩn để Orchestrator đưa ra quyết định tự động.

# 2. SCOPE
2.1 IN SCOPE

Task00 → Task06

Lỗi chất lượng ảnh

Lỗi OCR, region, segmentation, parsing, reasoning

Chiến lược retry / fail-fast

Human review flag decision

2.2 OUT OF SCOPE

Lỗi server, timeout toàn hệ thống

Lỗi do user upload sai file không phải ảnh

Lỗi thuộc Phase02/Phase03

# 3. RISK SEVERITY MODEL

Severity được chia làm 4 cấp:

Mức	Ý nghĩa
Critical	Dừng pipeline ngay, không retry
High	Retry 1 lần, nếu fail → dừng
Medium	Tiếp tục pipeline nhưng confidence giảm
Low	Không ảnh hưởng nhiều, ghi log nhẹ
# 4. RISK PROBABILITY MODEL
Mức	Tần suất ước tính
Frequent	> 20% trường hợp
Likely	10% – 20%
Occasional	2% – 10%
Rare	< 2%
# 5. RISK MATRIX (FULL TABLE)

Dưới đây là ma trận rủi ro đầy đủ cho toàn bộ Phase 01.

# 6. TASK00 RISKS – IMAGE QUALITY GATE
RISK 01 — ẢNH MỜ HOÀN TOÀN
```json
{
  "risk_id": "R00_01",
  "task": "task00_image_quality_gate",
  "severity": "critical",
  "probability": "likely",
  "impact": "ocr không thể đọc → pipeline vô nghĩa",
  "response": "fail_fast",
  "error_code": "E00-03",
  "human_review_flag": false
}
```
RISK 02 — ẢNH NGHIÊNG > 30°
```json
{
  "risk_id": "R00_02",
  "task": "task00_image_quality_gate",
  "severity": "high",
  "probability": "occasional",
  "impact": "crop + segmentation lệch nặng",
  "response": "reject_no_retry",
  "error_code": "E00-02",
  "human_review_flag": false
}
```
RISK 03 — BÀI QUÁ XA / PHẦN TRẮNG CHIẾM > 80%
```json
{
  "risk_id": "R00_03",
  "task": "task00_image_quality_gate",
  "severity": "critical",
  "probability": "likely",
  "impact": "không thấy bài → crop sai hoàn toàn",
  "response": "fail_fast",
  "error_code": "E00-04",
  "human_review_flag": false
}
```
# 7. TASK01 RISKS – OCR
RISK 04 — OCR TRẢ RỖNG
```json
{
  "risk_id": "R01_01",
  "task": "task01_ocr",
  "severity": "high",
  "probability": "occasional",
  "impact": "thiếu hoàn toàn text → các task sau vô nghĩa",
  "response": "retry_once",
  "error_code": "E01-01",
  "human_review_flag": true
}
```
RISK 05 — OCR NHIỄU NẶNG (CONFIDENCE < 0.45)
```json
{
  "risk_id": "R01_02",
  "task": "task01_ocr",
  "severity": "medium",
  "probability": "likely",
  "impact": "phải dựa vào segmentation + parsing",
  "response": "continue",
  "error_code": null,
  "human_review_flag": false
}
```
# 8. TASK02 RISKS – REGION DETECTION
RISK 06 — KHÔNG TÌM THẤY REGION
```json
{
  "risk_id": "R02_01",
  "task": "task02_region_detection",
  "severity": "high",
  "probability": "occasional",
  "impact": "không crop được bài → segmentation = empty",
  "response": "stop_no_retry",
  "error_code": "E02-01",
  "human_review_flag": true
}
```
RISK 07 — NHẦM NOTE THÀNH SOLUTION
```json
{
  "risk_id": "R02_02",
  "task": "task02_region_detection",
  "severity": "medium",
  "probability": "likely",
  "impact": "reasoning sai logic",
  "response": "continue",
  "error_code": null,
  "human_review_flag": false
}
```
# 9. TASK03 RISKS – LINE SEGMENTATION
RISK 08 — SEGMENTATION TRẢ RỖNG
```json
{
  "risk_id": "R03_01",
  "task": "task03_line_segmentation",
  "severity": "high",
  "probability": "occasional",
  "impact": "không có dòng → không thể parsing",
  "response": "retry_once",
  "error_code": "E03-01",
  "human_review_flag": true
}
```
RISK 09 — SAI THỨ TỰ DÒNG
```json
{
  "risk_id": "R03_02",
  "task": "task03_line_segmentation",
  "severity": "medium",
  "probability": "likely",
  "impact": "reasoning sai thứ tự bước giải",
  "response": "continue",
  "error_code": null,
  "human_review_flag": false
}
```
# 10. TASK04 RISKS – FORMULA PARSING
RISK 10 — KHÔNG PARSE ĐƯỢC FORMULA
```json
{
  "risk_id": "R04_01",
  "task": "task04_formula_parsing",
  "severity": "high",
  "probability": "occasional",
  "impact": "không sinh AST → reasoning thiếu thông tin",
  "response": "retry_once",
  "error_code": "E04-01",
  "human_review_flag": true
}
```
RISK 11 — AST SAI CẤU TRÚC
```json
{
  "risk_id": "R04_02",
  "task": "task04_formula_parsing",
  "severity": "medium",
  "probability": "rare",
  "impact": "formula không khớp text",
  "response": "continue",
  "error_code": null,
  "human_review_flag": false
}
```
# 11. TASK05 RISKS – REASONING PARSING
RISK 12 — REASONING CHUỖI RỜI RẠC
```json
{
  "risk_id": "R05_01",
  "task": "task05_reasoning_parsing",
  "severity": "medium",
  "probability": "likely",
  "impact": "độ chính xác reasoning giảm",
  "response": "continue",
  "error_code": null,
  "human_review_flag": false
}
```
RISK 13 — STEP KHÔNG CÓ NGHĨA
```json
{
  "risk_id": "R05_02",
  "task": "task05_reasoning_parsing",
  "severity": "medium",
  "probability": "occasional",
  "impact": "step_index không logic",
  "response": "continue",
  "error_code": null,
  "human_review_flag": false
}
```
# 12. TASK06 RISKS – ASSESSMENT PACKET
RISK 14 — PACKET THIẾU THÔNG TIN
```json
{
  "risk_id": "R06_01",
  "task": "task06_assessment_packet_builder",
  "severity": "high",
  "probability": "rare",
  "impact": "Phase02 không chấm được",
  "response": "stop",
  "error_code": "E06-01",
  "human_review_flag": true
}
```
# 13. HUMAN REVIEW DECISION TABLE
error_code	human_review_flag	Lý do
E00-xx	FALSE	ảnh quá kém → không ai xem lại để làm gì
E01-xx	TRUE	OCR lỗi → cần người đọc lại
E02-xx	TRUE	sai vùng → cần người đánh giá
E03-xx	TRUE	segmentation fail → cần xem ảnh
E04-xx	TRUE	formula parse sai → cần xem lại văn bản
E05-xx	FALSE	reasoning lệch nhẹ → không cần duyệt
E06-xx	TRUE	packet thiếu dữ liệu
# 14. NOTES

Orchestrator phải đọc file này để ra quyết định tự động.

Test Kit phải dựa vào danh sách risk_id này để tạo test-case.

Mọi rủi ro mới phát hiện phải thêm vào bảng này.

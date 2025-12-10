# 📄 04_PHASE01_EDGE_CASE_LIBRARY_V1_FULL.md

Version: 1.0

Module: Phase01 – Edge Case Library

Owner: ORION_CORE

Status: FINAL

# 1. PURPOSE

Tài liệu này định nghĩa tập hợp các trường hợp bất thường (edge cases) mà Phase01 có thể gặp phải khi xử lý ảnh bài làm của học sinh.

Mục đích:

Giúp ML training nhận biết các kiểu lỗi thực tế.

Giúp QA xây bộ test-case vững chắc.

Giúp Orchestrator dự đoán và xử lý các trường hợp hiếm gặp.

Tránh lỗi âm thầm gây tăng chi phí compute.

# 2. SCOPE
2.1 IN SCOPE

Các loại ảnh khó hoặc bất thường ảnh hưởng pipeline Task00–Task06.

Các dạng sai OCR, sai vùng, sai segmentation, sai parsing.

Các trường hợp học sinh viết không chuẩn, chụp lệch, thiếu sáng.

2.2 OUT OF SCOPE

Lỗi thuật toán nội bộ từng task.

Lỗi ở Phase02 (chấm bài) hoặc Phase03 (gợi ý sửa).

# 3. EDGE CASE CATEGORIES

Orion chuẩn hóa edge-case thành 6 nhóm lớn:

Input Quality Issues

OCR & Text Issues

Region Detection Issues

Line Segmentation Issues

Formula Parsing Issues

Reasoning Structure Issues

Dưới đây là FULL chi tiết từng nhóm.

# 4. INPUT QUALITY ISSUES (TASK00)
4.1 Ảnh mờ / mất nét
```json
{
  "case_id": "EC_IQ_001",
  "description": "Ảnh mờ khiến OCR không thể nhận dạng ký tự.",
  "symptom": "ocr_confidence < 0.45",
  "expected_behavior": "Task00 reject với error_code E00-03."
}
```
4.2 Ảnh nghiêng quá mức
```json
{
  "case_id": "EC_IQ_002",
  "description": "Ảnh bị nghiêng nhiều gây crop sai vùng.",
  "symptom": "orientation > 30.0",
  "expected_behavior": "Task00 reject hoặc warn tùy mức độ."
}
```
4.3 Ảnh thiếu sáng
```json
{
  "case_id": "EC_IQ_003",
  "description": "Thiếu sáng dẫn tới mất chi tiết.",
  "symptom": "brightness_score < 0.3",
  "expected_behavior": "Task00 reject."
}
```
4.4 Ảnh quá xa, bài nhỏ
```json
{
  "case_id": "EC_IQ_004",
  "description": "Học sinh chụp ảnh toàn bàn không cắt sát trang.",
  "symptom": "content_fill_ratio < 0.20",
  "expected_behavior": "Task00 reject."
}
```
# 5. OCR & TEXT ISSUES (TASK01)
5.1 Ký tự bị dính / rối
```json
{
  "case_id": "EC_OCR_001",
  "description": "Ký tự sát nhau hoặc dính mực gây sai nhận dạng.",
  "symptom": "raw_text chứa ký hiệu không hợp lệ",
  "expected_behavior": "Task01 tiếp tục nhưng confidence thấp; Task04 xử lý lại."
}
```
5.2 OCR trả về block trống
```json
{
  "case_id": "EC_OCR_002",
  "description": "OCR không phát hiện dòng nào.",
  "symptom": "ocr_blocks = []",
  "expected_behavior": "Orchestrator retry 1 lần; nếu tiếp tục fail → E01-02."
}
```
5.3 OCR tách sai dòng
```json
{
  "case_id": "EC_OCR_003",
  "description": "Một dòng bị chia thành nhiều block.",
  "symptom": "tokens rời rạc, box không đồng nhất",
  "expected_behavior": "Task03 cố gắng tái phân nhóm; nếu sai → reasoning không ổn định."
}
```
# 6. REGION DETECTION ISSUES (TASK02)
6.1 Không tìm thấy vùng bài làm
```json
{
  "case_id": "EC_RG_001",
  "description": "Region detection không tìm được problem/solution.",
  "symptom": "regions = []",
  "expected_behavior": "E02-01."
}
```
6.2 Crop sai vùng
```json
{
  "case_id": "EC_RG_002",
  "description": "Vùng crop không khớp dòng OCR.",
  "symptom": "crop box lệch > 20%",
  "expected_behavior": "Task03 gặp segmentation rỗng → E03-01."
}
```
6.3 Nhầm note thành bài giải
```json
{
  "case_id": "EC_RG_003",
  "description": "Các ghi chú bên lề bị hiểu nhầm là phần lời giải.",
  "symptom": "region_type = note nhưng confidence thấp",
  "expected_behavior": "Task03 cố gắng lọc; độ nhiễu reasoning tăng."
}
```
# 7. LINE SEGMENTATION ISSUES (TASK03)
7.1 Không phát hiện dòng
```json
{
  "case_id": "EC_LS_001",
  "description": "Cả bài là một mảng chữ liền nhau.",
  "symptom": "lines = []",
  "expected_behavior": "Retry 1 lần; nếu fail → E03-01."
}
```
7.2 Trộn dòng khác vị trí
```json
{
  "case_id": "EC_LS_002",
  "description": "Dòng trên – dưới bị nhận ngược.",
  "symptom": "line_id sắp theo box_y không đúng",
  "expected_behavior": "reasoning_chain sai thứ tự."
}
```
7.3 Split dòng không đúng
```json
{
  "case_id": "EC_LS_003",
  "description": "Một dòng bị chia làm hai mặc dù không có lý do.",
  "symptom": "hai box liền nhau với text ngắn bất thường",
  "expected_behavior": "Task04 gộp lại bằng rule."
}
```
# 8. FORMULA PARSING ISSUES (TASK04)
8.1 Không nhận được công thức
```json
{
  "case_id": "EC_FP_001",
  "description": "Không tìm được biểu thức toán học hợp lệ.",
  "symptom": "normalized_formula = []",
  "expected_behavior": "E04-01."
}
```
8.2 AST không parse được
```json
{
  "case_id": "EC_FP_002",
  "description": "LaTeX parse không thành AST.",
  "symptom": "parse_confidence < 0.5",
  "expected_behavior": "Orchestrator retry; nếu fail → E04-02."
}
```
8.3 Nhầm ký hiệu
```json
{
  "case_id": "EC_FP_003",
  "description": "Dấu + bị nhận thành t.",
  "symptom": "latex chứa ký hiệu không hợp lệ",
  "expected_behavior": "Task04 detect và sửa nếu có thể."
}
```
# 9. REASONING STRUCTURE ISSUES (TASK05)
9.1 Lập luận không theo dòng
```json
{
  "case_id": "EC_RS_001",
  "description": "Học sinh viết không theo thứ tự logic.",
  "symptom": "step_index rối",
  "expected_behavior": "reasoning_chain confidence giảm."
}
```
9.2 Lặp bước giải
```json
{
  "case_id": "EC_RS_002",
  "description": "Một bước viết hai lần.",
  "symptom": "text trùng nhau trong reasoning_chain",
  "expected_behavior": "Phase02 bỏ trùng."
}
```
# 10. NOTES

Mọi case_id phải là duy nhất.

Khi ML hoặc QA phát hiện case mới → thêm vào đây.

Không dùng pseudo JSON trong tài liệu này.

Orchestrator và TestKit liên kết trực tiếp với danh sách edge-case.

✅ FILE 01 — JSON_OUTPUT_STANDARD_V10.md

(Chuẩn JSON đầu ra duy nhất cho toàn hệ thống Phase 01)
# JSON_OUTPUT_STANDARD_V10
**Version:** 1.0  
**Owner:** Orion  
**Scope:** Chuẩn hóa toàn bộ output JSON của 7 TaskLoader trong Phase 01.  
**Mục tiêu:**  
- Tất cả output đều thống nhất.  
- Không để Trí Tâm suy đoán.  
- Đảm bảo chạy được trong môi trường production.  

---

# 1. NGUYÊN TẮC BẤT BIẾN (NON-NEGOTIABLE RULES)

1. JSON **luôn nằm trong code block**  
   ```json
   {
     "key": "value"
   }
   ```
Dùng snake_case cho toàn bộ key.

Không viết comment trong JSON.

Không trộn Markdown vào JSON.

Mọi output phải có trường:

next_task

error_codes (có thể rỗng)

trace_id (để tracking pipeline)

# 2. CẤU TRÚC CHUẨN CHO MỌI TASK PHASE 01

Tất cả 7 task phải tuân theo schema tổng quát này:
```json
{
  "trace_id": "uuid_1234",
  "task_id": "Task01",
  "input_image_id": "img_001",
  "output": {},
  "error_codes": [],
  "next_task": "Task02"
}
```
# 3. CHUẨN OUTPUT CHO TỪNG TASK
## Task 00 — Image Validation
```json
{
  "valid": true,
  "reasons": [],
  "flags": {
    "maybe_not_math": false,
    "maybe_wrong_exam": false,
    "too_blurry": false,
    "too_rotated": false,
    "too_much_noise": false
  },
  "suggested_action": "FORWARD",
  "next_task": "Task01",
  "trace_id": "uuid_1234"
}
```
## Task 01 — OCR ENGINE (Chuẩn sản xuất)
```json
{
  "page_id": 1,
  "blocks": [
    {
      "block_id": "blk_01",
      "block_index": 0,
      "type": "text",
      "bbox": { "x": 42, "y": 118, "width": 690, "height": 140 },
      "quality_score": 0.87,
      "source_engine": "tesseract_v5",
      "has_math_symbols": true,
      "lines": [
        {
          "line_id": "ln_01_01",
          "text_raw": "HS viết: x + 5 = 12",
          "confidence": 0.93,
          "line_bbox": { "x": 45, "y": 130, "width": 680, "height": 40 },
          "tokens": [
            { "token_id": "t_01", "value": "x", "type": "variable", "confidence": 0.96 },
            { "token_id": "t_02", "value": "+", "type": "operator", "confidence": 0.98 },
            { "token_id": "t_03", "value": "5", "type": "number", "confidence": 0.95 },
            { "token_id": "t_04", "value": "=", "type": "operator", "confidence": 0.99 },
            { "token_id": "t_05", "value": "12", "type": "number", "confidence": 0.94 }
          ]
        }
      ]
    }
  ],
  "overall_quality_score": 0.84,
  "next_task": "Task02",
  "trace_id": "uuid_1234"
}
```
## Task 02 — CROP ENGINE
```json
{
  "question_region": { "x": 41, "y": 80, "width": 705, "height": 210 },
  "answer_region": { "x": 41, "y": 290, "width": 705, "height": 240 },
  "confidence": 0.92,
  "next_task": "Task03",
  "trace_id": "uuid_1234"
}
```

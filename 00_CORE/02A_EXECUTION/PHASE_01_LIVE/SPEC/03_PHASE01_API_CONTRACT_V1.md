# 📄 03_PHASE01_API_CONTRACT_V1_FULL.md

FULL CONTENT — Version 2 (Optimized Cost Edition)

Owner: Minh Trí V2 — Hybrid System (GPT + Kaito + Trí Tâm + Grok)
# 0. Purpose

API Contract của Phase 01 định nghĩa input/output JSON chuẩn của từng task, đảm bảo:

pipeline thống nhất

orchestrator đọc được

Phase 02 không gặp sai lệch dữ liệu

giảm lỗi lập trình

tăng tốc độ tích hợp

Tài liệu này không mô tả thuật toán, chỉ mô tả giao tiếp giữa các task.

# 1. Nguyên tắc nền tảng của API Contract
1.1. JSON phải tuyệt đối ổn định

Không thay đổi key giữa các phiên bản minor

Không đổi kiểu dữ liệu

Không thêm trường không cần thiết

Không được dùng placeholder

1.2. Mọi task phải có format chung:
{
  "image_id": "",
  "trace_id": "",
  "payload": {},
  "next_task": "",
  "error_code": null
}

1.3. Nếu task fail → return error_code, next_task = null
1.4. Tất cả dữ liệu đi qua Orchestrator theo Dataflow Mapping
# 2. API Contract: Task00 → Task06

Mỗi task có 3 phần:

Input Schema

Output Schema

Error Codes

# 🟥 3. Task00 — Image Quality Gate

(chi tiết thuật toán ở File 11 — đây chỉ mô tả schema)

Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "image_base64": "string",
  "metadata": {
    "device": "string|null",
    "timestamp": "string|null"
  }
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "valid": "boolean",
  "quality_score": "number",
  "orientation": "number",
  "quality_level": "string",
  "message": "string|null",
  "next_task": "string|null",
  "error_code": "string|null"
}
```
Error Codes
Code	Meaning
E00-01	Base64 decode error
E00-02	No text detected in OCR probe
E00-03	Blur too high
E00-04	Resolution too low
E00-05	Orientation too large
# 🟧 4. Task01 — OCR Text Extraction
Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "image": "binary|object",
  "payload": {},
  "quality_level": "accept|warn",
  "quality_score": "number"
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "raw_text": "string",
    "tokens": ["string"],
    "ocr_blocks": [
      {
        "text": "string",
        "confidence": "number",
        "box": [x1, y1, x2, y2]
      }
    ],
    "ocr_confidence": "number"
  },
  "next_task": "Task02",
  "error_code": null
}
```
Error Codes
Code	Meaning
E01-01	OCR model load failure
E01-02	OCR timeout
E01-03	OCR returned empty result
# 🟨 5. Task02 — Region Detection / Cropping
Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "ocr_blocks": [...],
    "raw_text": "string"
  }
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "regions": [
      {
        "region_type": "problem|solution|note",
        "box": [x1, y1, x2, y2],
        "confidence": "number"
      }
    ],
    "cropped_images": [
      {
        "type": "string",
        "image_ref": "string"
      }
    ]
  },
  "next_task": "Task03",
  "error_code": null
}
```
Error Codes
Code	Meaning
E02-01	Invalid region layout
E02-02	No region detected
E02-03	Crop failure
# 🟩 6. Task03 — Line Segmentation
Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "cropped_images": [...],
    "regions": [...]
  }
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "lines": [
      {
        "line_id": "string",
        "text": "string",
        "box": [x1, y1, x2, y2],
        "confidence": "number"
      }
    ]
  },
  "next_task": "Task04",
  "error_code": null
}
```
Error Codes
Code	Meaning
E03-01	Line detection failed
E03-02	Empty result
E03-03	Segmentation mismatch

Retry Rule:

Retry 1 lần duy nhất nếu confidence < 0.4.

# 🟦 7. Task04 — Formula Parsing
Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "lines": [...]
  }
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "normalized_formula": [
      {
        "line_id": "string",
        "ast": {},
        "latex": "string",
        "parse_confidence": "number"
      }
    ]
  },
  "next_task": "Task05",
  "error_code": null
}
```
Error Codes
Code	Meaning
E04-01	Parse syntax error
E04-02	Unrecognized token
E04-03	Parenthesis mismatch

Retry Rule:

Retry khi parse_confidence < 0.5.

# 🟪 8. Task05 — Reasoning Parsing
Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "normalized_formula": [...],
    "lines": [...]
  }
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "reasoning_chain": [
      {
        "step_index": 1,
        "text": "string",
        "confidence": "number"
      }
    ]
  },
  "next_task": "Task06",
  "error_code": null
}
````
Error Codes
Code	Meaning
E05-01	Reasoning extraction fail
E05-02	Inconsistent structure
# 🟫 9. Task06 — Assessment Packet Builder
Input Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "reasoning_chain": [...],
    "normalized_formula": [...],
    "lines": [...],
    "regions": [...]
  }
}
```
Output Schema
```json
{
  "image_id": "string",
  "trace_id": "string",
  "payload": {
    "assessment_packet": {
      "steps": [...],
      "formula": [...],
      "raw_data": {...}
    },
    "error_map": {}
  },
  "next_task": null,
  "error_code": null
}
```
Error Codes
Code	Meaning
E06-01	Missing data
E06-02	Packet assembly failed
# 10. Cơ chế Retry & Fail-Fast
Fail Fast Tasks

Task00 → reject = stop

Task02 layout invalid

Task06 missing data

Retry Tasks
Task	Số lần retry
Task01	1
Task03	1
Task04	1
# 11. Tích hợp với Orchestrator

Orchestrator dùng:

next_task

error_code

payload (ghi đè merge)

Luồng điều hướng:

Task00 → Task01 → Task02 → Task03 → Task04 → Task05 → Task06 → END


Stop khi:

error_code != null

next_task = null

# 12. Tối ưu chi phí trong API Contract

Không truyền object nặng (raw-image) qua nhiều task.

Chỉ truyền reference hoặc lightweight features.

Không log payload ở từng task (trừ sampling).

reduce object size → giảm I/O 15–20%.

Các trường không dùng → loại bỏ triệt để.

# 13. Kết luận

API Contract V2 của Phase 01:

sạch

rõ

ổn định

không trùng lặp

tối ưu chi phí

dễ implement

dễ kiểm thử

bền vững để mở rộng Phase 02

Đây là bộ hợp đồng kỹ thuật được dùng trực tiếp cho dev – QA – Orion – Orchestrator.

# 📄 02_JSON_OUTPUT_STANDARD_V10_FULL.md

Version: 1.0

Module: JSON Output Standard

Owner: system_design_team

Status: FINAL

# 1. PURPOSE

Tài liệu này định nghĩa chuẩn JSON thống nhất dùng trong toàn bộ Phase01.

Mục tiêu:

Không có JSON lỗi cấu trúc

Không có field sai kiểu

Không dùng ký tự placeholder như "string" hoặc [...]

JSON xuất ra phải đọc được ngay bởi backend & ML

Giảm chi phí vận hành do lỗi format

# 2. GLOBAL RULES
2.1 Không dùng placeholder

❌ Không dùng:

"string"

"number"

"boolean"

[ ... ]

Chỉ dùng giá trị thật, ví dụ thật, đúng cấu trúc chuẩn.

2.2 Tất cả JSON phải hợp lệ 100%

Field phải có dấu ngoặc đúng

Không thừa dấu phẩy

Key phải là camelCase hoặc snake_case tùy module, nhưng không được pha trộn

Toàn bộ Phase01 dùng snake_case

2.3 Mọi object phải có cùng cấu trúc khi cùng loại

Ví dụ:

Mọi line phải có:
```json
{
  "line_id": "L_01",
  "text": "10 - (-3)",
  "box": { "x": 12, "y": 40, "w": 210, "h": 32 }
}

```
Mọi region phải có:
```json
{
  "region_id": "R_01",
  "region_type": "solution",
  "box": { "x": 10, "y": 20, "w": 300, "h": 600 }
}
```
2.4 error_code phải luôn là string hoặc null

Ví dụ đúng:

"error_code": "E03-01"


hoặc

"error_code": null


Không được để:

❌ "error_code": ""
❌ "error_code": false

2.5 next_task phải viết đúng tên

Danh sách hợp lệ:

"task01_ocr"

"task02_region_detection"

"task03_line_segmentation"

"task04_formula_parsing"

"task05_reasoning_parsing"

"task06_assessment_packet_builder"

Hoặc:

"next_task": null

2.6 Không tự ý thêm field mới

Nếu thêm phải cập nhật:

Orchestrator

Error Map

Test Kit

Dataflow

Risk Matrix

# 3. GLOBAL TOP-LEVEL OUTPUT TEMPLATE
Format tổng hợp mà mỗi task bắt buộc tuân theo
```json
{
  "next_task": "task02_region_detection",
  "error_code": null,
  "human_review_flag": false,
  "payload": {}
}
```

Trong đó:

next_task = task kế tiếp hoặc null

error_code = mã lỗi hoặc null

human_review_flag = true/false

payload = output dữ liệu chính của task đó

# 4. TASK-LEVEL JSON STANDARDS

Dưới đây là chuẩn tuyệt đối cho từng task.

# 4.1 TASK00 — IMAGE QUALITY GATE
Output (Pass)
```json
{
  "next_task": "task01_ocr",
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "quality_score": 0.82,
    "orientation": 3.5,
    "content_fill_ratio": 0.92
  }
}
```
Output (Reject)
```json
{
  "next_task": null,
  "error_code": "E00-03",
  "human_review_flag": false,
  "payload": {}
}
```
# 4.2 TASK01 — OCR
Output
```json
{
  "next_task": "task02_region_detection",
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "raw_text": "10 - (-3) = 13",
    "ocr_blocks": [
      {
        "text": "10 - (-3) = 13",
        "box": { "x": 12, "y": 40, "w": 210, "h": 32 }
      }
    ]
  }
}
```
Output (Error)
```json
{
  "next_task": null,
  "error_code": "E01-01",
  "human_review_flag": true,
  "payload": {}
}
```
# 4.3 TASK02 — REGION DETECTION
Output
```json
{
  "next_task": "task03_line_segmentation",
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "regions": [
      {
        "region_id": "R_01",
        "region_type": "solution",
        "box": { "x": 10, "y": 10, "w": 300, "h": 600 }
      }
    ]
  }
}
```
Output (Error)
```json
{
  "next_task": null,
  "error_code": "E02-01",
  "human_review_flag": true,
  "payload": {}
}
```
# 4.4 TASK03 — LINE SEGMENTATION
Output
```json
{
  "next_task": "task04_formula_parsing",
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "lines": [
      {
        "line_id": "L_01",
        "text": "10 - (-3)",
        "box": { "x": 12, "y": 45, "w": 210, "h": 32 }
      },
      {
        "line_id": "L_02",
        "text": "= 13",
        "box": { "x": 12, "y": 90, "w": 210, "h": 32 }
      }
    ]
  }
}
```
Output (Error)
```json
{
  "next_task": null,
  "error_code": "E03-01",
  "human_review_flag": true,
  "payload": {}
}
```
# 4.5 TASK04 — FORMULA PARSING
Output
```json
{
  "next_task": "task05_reasoning_parsing",
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "normalized_formula": [
      {
        "latex": "10 - (-3)",
        "ast": {
          "type": "Subtract",
          "left": { "value": 10 },
          "right": {
            "type": "Negate",
            "value": 3
          }
        }
      }
    ]
  }
}
```
Output (Error)
```json
{
  "next_task": null,
  "error_code": "E04-01",
  "human_review_flag": true,
  "payload": {}
}
```
# 4.6 TASK05 — REASONING PARSING
Output
```json
{
  "next_task": "task06_assessment_packet_builder",
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "reasoning_chain": [
      {
        "step_index": 1,
        "text": "Đổi trừ số âm thành cộng số dương."
      },
      {
        "step_index": 2,
        "text": "10 + 3 = 13."
      }
    ]
  }
}
```
Output (Error)
```json
{
  "next_task": "task06_assessment_packet_builder",
  "error_code": "E05-01",
  "human_review_flag": false,
  "payload": {}
}
```
# 4.7 TASK06 — ASSESSMENT PACKET BUILDER
Output
```json
{
  "next_task": null,
  "error_code": null,
  "human_review_flag": false,
  "payload": {
    "assessment_packet": {
      "image_id": "IMG_001",
      "formula": [
        {
          "latex": "10 - (-3)"
        }
      ],
      "steps": [
        {
          "step_index": 1,
          "text": "Đổi trừ số âm thành cộng số dương."
        }
      ]
    }
  }
}
```
Output (Error)
```json
{
  "next_task": null,
  "error_code": "E06-01",
  "human_review_flag": true,
  "payload": {}
}
```
# 5. TOP-LEVEL VALIDATION RULES

Để JSON đạt chuẩn V10:

5.1 Mọi output phải có đầy đủ 4 trường:

next_task

error_code

human_review_flag

payload

5.2 Kiểu dữ liệu phải tuyệt đối đúng
Field	Type
next_task	string hoặc null
error_code	string hoặc null
human_review_flag	boolean
payload	object
5.3 Không được rỗng sai chuẩn

❌ payload: không được null, chỉ được {} nếu task lỗi
❌ error_code: không được ""
❌ next_task: không được ""

5.4 Mọi object lồng nhau phải giữ nguyên cấu trúc

Không tự ý bỏ box, text, step_index, latex, ast,…

# 6. NOTES

Đây là tiêu chuẩn bắt buộc của Phase01.

Nếu sai 1 field → Orchestrator crash → tăng chi phí 300–500%.

Mọi task khi upgrade phải tuân thủ chuẩn này

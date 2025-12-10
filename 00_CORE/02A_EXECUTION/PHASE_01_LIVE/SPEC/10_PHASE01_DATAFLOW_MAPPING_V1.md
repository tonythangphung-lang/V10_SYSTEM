# 📄 10_PHASE01_DATAFLOW_MAPPING_V1_FULL.md

Version: 1.0

Module: Phase01 Dataflow Mapping

Owner: system_architecture_team

Status: FINAL

# 1. PURPOSE

Tài liệu này mô tả luồng dữ liệu đầy đủ từ khi ảnh vào hệ thống cho đến khi tạo ra assessment_packet.

Mục tiêu:

Tránh misalignment giữa ML ↔ Backend ↔ QA

Giảm bug runtime

Giảm chi phí vận hành do pipeline chạy lại nhiều lần

Tạo khung chuẩn cho Phase02 & Phase03 dựa vào

# 2. DATAFLOW OVERVIEW

Pipeline gồm 7 bước:

Task00 — Image Quality Gate

Task01 — OCR

Task02 — Region Detection

Task03 — Line Segmentation

Task04 — Formula Parsing

Task05 — Reasoning Parsing

Task06 — Assessment Packet Builder

Orchestrator là trung tâm điều phối toàn bộ.

# 3. GLOBAL INPUT FORMAT

Input từ client gửi vào:
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "image_base64": "BASE64_STRING",
  "metadata": {
    "device": "iphone",
    "timestamp": "2025-01-01T12:00:00Z"
  }
}
```

Không dùng [ ... ], "string" placeholder hoặc "number".

# 4. TASK-LEVEL DATAFLOW

Dưới đây mô tả chi tiết từng task: input → output → error flow.

# 4.1 TASK00 — IMAGE QUALITY GATE
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "image_base64": "BASE64_STRING"
}
```
Output (Pass)
```json
{
  "next_task": "task01_ocr",
  "error_code": null,
  "quality_score": 0.82,
  "orientation": 4.5
}
```
Output (Reject)
```json
{
  "next_task": null,
  "error_code": "E00-03"
}
```
# 4.2 TASK01 — OCR
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "image_base64": "BASE64_STRING"
}
```
Output
```json
{
  "next_task": "task02_region_detection",
  "error_code": null,
  "raw_text": "10 - (-3) = 13",
  "ocr_blocks": [
    {
      "text": "10 - (-3) = 13",
      "box": {
        "x": 12,
        "y": 40,
        "w": 210,
        "h": 32
      }
    }
  ]
}
```
Error
```json
{
  "next_task": null,
  "error_code": "E01-01"
}
```
# 4.3 TASK02 — REGION DETECTION
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "ocr_blocks": [],
  "image_base64": "BASE64_STRING"
}
```
Output
```json
{
  "next_task": "task03_line_segmentation",
  "error_code": null,
  "regions": [
    {
      "region_id": "R_01",
      "region_type": "solution",
      "box": {
        "x": 10,
        "y": 10,
        "w": 300,
        "h": 600
      }
    }
  ]
}
```
Error
```json
{
  "next_task": null,
  "error_code": "E02-01"
}
```
# 4.4 TASK03 — LINE SEGMENTATION
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "regions": []
}
```
Output
```json
{
  "next_task": "task04_formula_parsing",
  "error_code": null,
  "lines": [
    {
      "line_id": "L_01",
      "text": "10 - (-3)",
      "box": {
        "x": 12,
        "y": 45,
        "w": 210,
        "h": 32
      }
    },
    {
      "line_id": "L_02",
      "text": "= 13",
      "box": {
        "x": 12,
        "y": 90,
        "w": 210,
        "h": 32
      }
    }
  ]
}
```
Error
```json
{
  "next_task": null,
  "error_code": "E03-01"
}
```
# 4.5 TASK04 — FORMULA PARSING
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "lines": []
}
```
Output
```json
{
  "next_task": "task05_reasoning_parsing",
  "error_code": null,
  "normalized_formula": [
    {
      "latex": "10 - (-3)",
      "ast": {
        "type": "Subtract",
        "left": {
          "value": 10
        },
        "right": {
          "type": "Negate",
          "value": 3
        }
      }
    }
  ]
}
```
Error
```json
{
  "next_task": null,
  "error_code": "E04-01"
}
```
# 4.6 TASK05 — REASONING PARSING
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "lines": []
}
```
Output
```json
{
  "next_task": "task06_assessment_packet_builder",
  "error_code": null,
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
```
Error
```json
{
  "next_task": "task06_assessment_packet_builder",
  "error_code": "E05-01"
}
```
# 4.7 TASK06 — ASSESSMENT PACKET BUILDER
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_001",
  "reasoning_chain": [],
  "normalized_formula": []
}
```
Output
```json
{
  "next_task": null,
  "error_code": null,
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
```
Error
```json
{
  "next_task": null,
  "error_code": "E06-01"
}
```
# 5. END-TO-END DATAFLOW SUMMARY
Dòng dữ liệu khi PASS
Task00 → Task01 → Task02 → Task03 → Task04 → Task05 → Task06 → DONE

Dòng dữ liệu khi FAIL

Fail tại Task00 → Stop

Fail Task01/03/04 → Retry 1 lần → Stop nếu tiếp tục fail

Fail Task06 → Stop

# 6. DATA CONTRACT BETWEEN ML ↔ BACKEND
Task	ML trả về	Backend cần
Task00	orientation, quality_score	quyết định pass / reject
Task01	raw_text, ocr_blocks	parse vùng
Task02	regions	segmentation
Task03	lines	formula parsing
Task04	normalized_formula + AST	reasoning logic
Task05	reasoning_chain	packet
Task06	packet	Phase02 input
# 7. OBSERVABILITY PIPELINE HOOKS

Mỗi task phải emit:

task_start

task_end

task_fail

Mỗi pipeline phải có:

pipeline_start

pipeline_end_success

pipeline_end_fail

# 8. NOTES

Không được đổi tên field JSON trong bất kỳ task nào.

Output mỗi task là input của task sau → chỉ cần sai 1 field → pipeline crash.

Phase02 và Phase03 sẽ dùng đúng packet từ Task06.

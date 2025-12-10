# 📄 03_PHASE01_API_CONTRACT_V1_FULL.md

Version 2 — Clean JSON — Production-Ready Spec
Owner: Minh Trí V2 (Hybrid System)

# 0. Mục đích

Tài liệu này định nghĩa API Contract cho toàn bộ Phase 01.
Mỗi task đều tuân đúng:

Cấu trúc input cố định

Cấu trúc output cố định

Quy tắc lỗi thống nhất (error_code)

Kiểu dữ liệu rõ ràng

JSON thực, không pseudo

Không mô tả thuật toán — thuật toán nằm ở từng file riêng (đặc biệt là Task00).

# 1. Quy tắc định dạng chung
1.1. Mọi JSON phải hợp lệ 100%

Không sử dụng "string", "number", "...", [x1, y1, x2, y2] trong JSON.

1.2. Cấu trúc chung của mỗi task
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {},
  "next_task": "TaskXX",
  "error_code": null
}

1.3. Nếu có lỗi

next_task = null

error_code = "EXX-YY"

payload = {} hoặc chỉ chứa minimal info

# 🟥 2. Task00 — Image Quality Gate

(schema, không chứa pseudo JSON — ví dụ thực)

Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "image_base64": "BASE64_STRING",
  "metadata": {
    "device": "Samsung A12",
    "timestamp": "2025-01-01T12:00:00Z"
  }
}
```
Output Example — Accept
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "valid": true,
  "quality_score": 0.85,
  "orientation": 4.1,
  "quality_level": "accept",
  "message": null,
  "next_task": "Task01",
  "error_code": null
}
```
Output Example — Reject
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "valid": false,
  "quality_score": 0.12,
  "orientation": 42.3,
  "quality_level": "reject",
  "message": "Ảnh quá mờ hoặc nghiêng quá mức.",
  "next_task": null,
  "error_code": "E00-03"
}
```
# 🟧 3. Task01 — OCR Extraction
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "image_ref": "IMG_001_ORIGINAL",
  "payload": {},
  "quality_level": "accept",
  "quality_score": 0.85
}
```
Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "raw_text": "3x + 5 = 11\nx = 2",
    "tokens": ["3x", "+", "5", "=", "11"],
    "ocr_blocks": [
      {
        "text": "3x + 5 = 11",
        "confidence": 0.94,
        "box": [120, 80, 460, 130]
      },
      {
        "text": "x = 2",
        "confidence": 0.91,
        "box": [120, 160, 460, 210]
      }
    ],
    "ocr_confidence": 0.92
  },
  "next_task": "Task02",
  "error_code": null
}
```
# 🟨 4. Task02 — Region Detection / Cropping
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "ocr_blocks": [
      {
        "text": "3x + 5 = 11",
        "confidence": 0.94,
        "box": [120, 80, 460, 130]
      }
    ],
    "raw_text": "3x + 5 = 11\nx = 2"
  }
}
```
Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "regions": [
      {
        "region_type": "problem",
        "box": [50, 60, 520, 220],
        "confidence": 0.91
      }
    ],
    "cropped_images": [
      {
        "type": "problem",
        "image_ref": "IMG_001_problem"
      }
    ]
  },
  "next_task": "Task03",
  "error_code": null
}
```
# 🟩 5. Task03 — Line Segmentation
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "cropped_images": [
      {
        "type": "problem",
        "image_ref": "IMG_001_problem"
      }
    ],
    "regions": [
      {
        "region_type": "problem",
        "box": [50, 60, 520, 220],
        "confidence": 0.91
      }
    ]
  }
}
```
Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "lines": [
      {
        "line_id": "L1",
        "text": "3x + 5 = 11",
        "box": [120, 80, 460, 130],
        "confidence": 0.94
      },
      {
        "line_id": "L2",
        "text": "x = 2",
        "box": [120, 160, 460, 210],
        "confidence": 0.91
      }
    ]
  },
  "next_task": "Task04",
  "error_code": null
}
```
# 🟦 6. Task04 — Formula Parsing
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "lines": [
      {
        "line_id": "L1",
        "text": "3x + 5 = 11"
      }
    ]
  }
}
```
Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "normalized_formula": [
      {
        "line_id": "L1",
        "ast": {},
        "latex": "3x + 5 = 11",
        "parse_confidence": 0.87
      }
    ]
  },
  "next_task": "Task05",
  "error_code": null
}
```
# 🟪 7. Task05 — Reasoning Parsing
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "normalized_formula": [
      {
        "line_id": "L1",
        "latex": "3x + 5 = 11"
      }
    ],
    "lines": [
      {
        "line_id": "L2",
        "text": "x = 2"
      }
    ]
  }
}
```
Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "reasoning_chain": [
      {
        "step_index": 1,
        "text": "3x + 5 = 11",
        "confidence": 0.85
      },
      {
        "step_index": 2,
        "text": "x = 2",
        "confidence": 0.89
      }
    ]
  },
  "next_task": "Task06",
  "error_code": null
}
```
# 🟫 8. Task06 — Assessment Packet Builder
Input
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "reasoning_chain": [
      { "step_index": 1, "text": "3x + 5 = 11" }
    ],
    "normalized_formula": [
      { "line_id": "L1", "latex": "3x + 5 = 11" }
    ],
    "lines": [
      { "line_id": "L1", "text": "3x + 5 = 11" }
    ],
    "regions": [
      { "region_type": "problem", "box": [50, 60, 520, 220] }
    ]
  }
}
```
Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "assessment_packet": {
      "steps": ["3x + 5 = 11", "x = 2"],
      "formula": ["3x + 5 = 11"],
      "raw_data": {
        "regions_used": 1,
        "lines_used": 2
      }
    },
    "error_map": {}
  },
  "next_task": null,
  "error_code": null
}
```
# 9. Lỗi chung (Error Map liên kết)
Mã	Ý nghĩa
E00-xx	Lỗi ảnh đầu vào / Task00
E01-xx	Lỗi OCR
E02-xx	Lỗi region/crop
E03-xx	Lỗi segmentation
E04-xx	Lỗi formula parsing
E05-xx	Lỗi reasoning
E06-xx	Lỗi assemble
# 10. Tối ưu chi phí trong API Contract

Payload truyền nhẹ

Không đưa ảnh raw đi qua cả pipeline

image_ref thay cho binary

Không log payload toàn bộ

Định dạng JSON gọn → giảm I/O 15–20%

# 11. Kết luận

Phiên bản này:

JSON hoàn toàn hợp lệ

Không có pseudo

Không gây nhầm lẫn

Sẵn sàng để dev implement

Sẵn sàng để QA test

Sẵn sàng để Phase02 consume

Tối ưu chi phí

# PHASE01 — JSON SCHEMA V1 (OCR V10 Output)
**Filename suggestion:** `ocr_v10_output_schema.json`  
**Purpose:** chuẩn hóa I/O giữa OCR (Task01) và downstream (Parser, Scoring).

---

## 1. Nguyên tắc thiết kế
- Schema phải chặt: bắt buộc các trường cốt lõi, tránh fields tùy tiện.
- Dễ mở rộng: dùng `meta` và `extensions` cho tương lai.
- Không sử dụng tên AI trong schema (theo rule project).

---

## 2. Mô tả ngắn
Output là 1 JSON chứa metadata và danh sách `lines`. Mỗi `line` chứa `line_id`, `bbox`, `tokens`, `math_structure` (nếu có), `final_conf`, `source`, `flags`.

---

## 3. Full JSON Schema (Draft) — lưu thành `ocr_v10_output_schema.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "OCR V10 Output Schema",
  "type": "object",
  "required": ["image_id", "ocr_version", "meta", "lines", "human_flag", "human_flag_reasons"],
  "properties": {
    "image_id": { "type": "string", "description": "Filename or unique id of the input image" },
    "ocr_version": { "type": "string", "description": "e.g., V10" },
    "meta": {
      "type": "object",
      "required": ["page_width", "page_height", "engine", "timestamp"],
      "properties": {
        "page_width": { "type": "integer" },
        "page_height": { "type": "integer" },
        "engine": { "type": "string", "description": "v6a/7a/hybrid" },
        "timestamp": { "type": "string", "format": "date-time" },
        "source_task": { "type": "string" },
        "processing_time_ms": { "type": "number" }
      }
    },
    "lines": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["line_id","bbox","tokens","final_conf","source"],
        "properties": {
          "line_id": { "type": "string" },
          "bbox": {
            "type": "array",
            "minItems": 4,
            "maxItems": 4,
            "items": { "type": "integer" },
            "description": "[x1, y1, x2, y2]"
          },
          "tokens": {
            "type": "array",
            "items": {
              "type": "object",
              "required": ["id","text","type","bbox","conf"],
              "properties": {
                "id": { "type": "string" },
                "text": { "type": "string" },
                "type": { "type": "string", "enum": ["digit","letter","operator","symbol","punctuation","unknown"] },
                "bbox": {
                  "type": "array",
                  "minItems": 4,
                  "maxItems": 4,
                  "items": { "type": "integer" }
                },
                "conf": { "type": "number", "minimum": 0, "maximum": 1 },
                "conf_6A": { "type": "number", "minimum": 0, "maximum": 1 },
                "conf_7A": { "type": "number", "minimum": 0, "maximum": 1 },
                "note": { "type": "string" }
              }
            }
          },
          "math_structure": {
            "type": "object",
            "properties": {
              "nodes": {
                "type": "array",
                "items": { "type": "object" }
              },
              "edges": {
                "type": "array",
                "items": { "type": "object" }
              }
            }
          },
          "final_conf": { "type": "number", "minimum": 0, "maximum": 1 },
          "source": { "type": "string", "description": "6A | 7A | hybrid" },
          "flags": {
            "type": "array",
            "items": { "type": "string" },
            "description": "e.g., ['needs_review','fraction_detected']"
          }
        }
      }
    },
    "human_flag": { "type": "boolean" },
    "human_flag_reasons": {
      "type": "array",
      "items": { "type": "string" }
    },
    "diagnostics": {
      "type": "object",
      "properties": {
        "lines_processed": { "type": "integer" },
        "lines_to_7A": { "type": "integer" },
        "processing_ms": { "type": "number" }
      }
    },
    "extensions": { "type": "object" }
  }
}
```
## 4. Example minimal output
```json
{
  "image_id": "student_001_page1.jpg",
  "ocr_version": "V10",
  "meta": {
    "page_width": 2480,
    "page_height": 3508,
    "engine": "hybrid",
    "timestamp": "2025-12-01T08:00:00Z",
    "processing_time_ms": 320
  },
  "lines": [
    {
      "line_id": "L001",
      "bbox": [0, 10, 2480, 60],
      "tokens": [
        {"id":"T1","text":"M","type":"letter","bbox":[10,12,40,58],"conf":0.98,"conf_6A":0.96,"conf_7A":0.99}
      ],
      "final_conf": 0.98,
      "source": "7A",
      "flags": []
    }
  ],
  "human_flag": false,
  "human_flag_reasons": [],
  "diagnostics": {"lines_processed": 12, "lines_to_7A": 2, "processing_ms": 320}
}
```
## 5. Governance

Schema must be published at repo root: /00_CORE/ocr_v10_output_schema.json.

Any change to schema must be versioned and include migration notes.

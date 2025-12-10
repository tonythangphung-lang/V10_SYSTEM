# PHASE01_API_CONTRACT_V1.md
## API Contract — Phase 01 V10

---

# 1. Quy tắc toàn hệ API
- Tất cả API trả về JSON chuẩn.
- Không trả về HTML, text rời.
- Mọi API phải có:  
  - image_id  
  - trace_id  
  - next_task  
  - error_code (nếu thất bại)

---

# 2. API từng Task

---

## 🟦 Task00 — /validate_image
### Input
```json
{
  "image_base64": "<base64>"
}
```

### Output
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "valid": true,
  "quality_score": 0.92,
  "orientation": 0,
  "next_task": "Task01"
}
```

---

## 🟦 Task01 — /ocr
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "blocks": [
    {
      "block_id": "blk_01",
      "type": "text",
      "bbox": { "x": 10, "y": 20, "width": 650, "height": 200 },
      "lines": []
    }
  ],
  "overall_quality_score": 0.84,
  "next_task": "Task02"
}
```

---

## 🟦 Task02 — /crop
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "question_region": { "x": 10, "y": 40, "width": 650, "height": 220 },
  "answer_region": { "x": 10, "y": 260, "width": 650, "height": 450 },
  "next_task": "Task03"
}
```

---

## 🟦 Task03 — /line_segment
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "lines": [
    { "line_id": "ln_01", "text_raw": "x + 5 = 12", "confidence": 0.93 }
  ],
  "next_task": "Task04"
}
```

---

## 🟦 Task04 — /formula_parse
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "formulas": [
    { "id": "f01", "raw": "x + 5 = 12", "normalized": "x+5=12" }
  ],
  "next_task": "Task05"
}
```

---

## 🟦 Task05 — /reasoning_parse
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "reasoning_chain": [
    { "step": 1, "text": "x + 5 = 12" }
  ],
  "next_task": "Task06"
}
```

---

## 🟦 Task06 — /assessment
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_1234",
  "assessment_packet": {
    "normalized_steps": [],
    "error_map": {}
  }
}
```

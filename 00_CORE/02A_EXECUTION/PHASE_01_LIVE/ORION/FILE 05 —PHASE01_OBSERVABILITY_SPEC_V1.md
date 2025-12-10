# PHASE01_OBSERVABILITY_SPEC_V1

(Chuẩn log — monitoring — tracing để chạy production)
---

## 1. LOG FORMAT CHUẨN

```json
{
  "timestamp": "2025-01-01T12:00:00Z",
  "trace_id": "uuid_1234",
  "task_id": "Task01",
  "latency_ms": 241,
  "status": "SUCCESS",
  "error_codes": []
}
```
## 2. EVENT BẮT BUỘC GHI LOG
Task	Sự kiện
00	ảnh invalid, flags bật
01	ocr_quality_score
02	crop_confidence
03	số dòng detect
04	parse_success
05	reasoning_path
06	kết quả đúng/sai

## 3. HUMAN_REVIEW_FLAG RULES

Bật flag khi confidence < 0.75

Bật flag khi formula_tree không parse được

Bật flag khi HS trả lời nhưng thiếu bước giải

## 4. MONITORING KPI

Latency từng Task

Error rate

OCR quality over time


---


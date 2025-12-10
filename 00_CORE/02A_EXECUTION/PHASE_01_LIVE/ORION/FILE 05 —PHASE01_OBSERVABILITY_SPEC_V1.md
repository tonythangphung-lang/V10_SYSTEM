# PHASE01_OBSERVABILITY_SPEC_V1.md
## Hệ quan sát & logging chuẩn V10 Phase 01

---

# 1. Log format bắt buộc
```json
{
  "trace_id": "uuid_1234",
  "image_id": "IMG_002",
  "task": "Task03",
  "latency_ms": 132,
  "input_size_kb": 311,
  "output_size_kb": 201,
  "error_code": null,
  "human_review_flag": false,
  "timestamp": "2025-01-12T07:32:21Z"
}
```

---

# 2. Event bắt buộc
| Event | Khi nào xảy ra |
|-------|----------------|
| task_start | Bắt đầu task |
| task_end | Hoàn thành task |
| error_detected | Task trả về error |
| human_review_required | Pipeline nghi ngờ |
| malformed_json | JSON output không hợp lệ |
| edge_case_detected | Khớp với 30 edge-case |

---

# 3. Human review flag
- Bật khi:
  - confidence < 0.55  
  - nghi ngờ mất dòng  
  - nghi ngờ crop lệch  
  - chữ quá nhòe  
  - token không hợp lệ  

---

# 4. Performance Metrics
- Mỗi task phải xuất:
  - `latency_ms`  
  - `token_count`  
  - `line_count`  

---

# 5. Dashboard yêu cầu
- Error distribution theo task  
- Trend ảnh mờ  
- Tỉ lệ crop fail  
- Tỉ lệ lỗi reasoning  

---

# 6. Kết luận
Observability là xương sống của hệ thống; mọi bản triển khai phải bật đầy đủ log.

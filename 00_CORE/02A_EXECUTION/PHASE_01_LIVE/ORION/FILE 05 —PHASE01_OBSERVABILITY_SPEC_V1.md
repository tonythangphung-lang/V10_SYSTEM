# PHASE01_OBSERVABILITY_SPEC_V1

(Chuẩn log — monitoring — tracing để chạy production)
---

# 1. LOG FORMAT CHUẨN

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
2. EVENT BẮT BUỘC GHI LOG
Task	Sự kiện
00	ảnh invalid, flags bật
01	ocr_quality_score
02	crop_confidence
03	số dòng detect
04	parse_success
05	reasoning_path
06	kết quả đúng/sai
3. HUMAN_REVIEW_FLAG RULES

Bật flag khi confidence < 0.75

Bật flag khi formula_tree không parse được

Bật flag khi HS trả lời nhưng thiếu bước giải

4. MONITORING KPI

Latency từng Task

Error rate

OCR quality over time


---

# ✅ **4. PHASE01_RISK_MATRIX_V1.md**  
*(Ma trận rủi ro chuẩn doanh nghiệp — có mitigation rõ ràng)*

# PHASE01_RISK_MATRIX_V1

---

# 1. BẢNG RỦI RO

| ID | Risk | Impact | Likelihood | Risk Level | Mitigation |
|----|------|---------|-------------|------------|-------------|
| R01 | OCR sai hoàn toàn | High | Medium | High | 2-engine OCR |
| R02 | Crop lệch | High | High | High | heuristic + ML |
| R03 | Tokenization sai | Medium | Medium | Medium | rule-based check |
| R04 | Reasoning sai | High | Low | Medium | dual-check |
| R05 | HS gửi ảnh linh tinh | High | High | High | Task00 bắt hết |
| R06 | Ảnh mờ | Medium | High | High | blur detection |
| R07 | Noise từ vở ô ly | Medium | Medium | Medium | adaptive filter |
| R08 | Lỗi hạ tầng ML | High | Low | Medium | retry + fallback |

---

# 2. TRIẾT LÝ THIẾT KẾ RỦI RO
- “Fail early” — chết ở Task00, không lan sang Task sau.  
- “Predictable Failure” — lỗi biết tên ngay lập tức.  
- “Human-in-the-loop” — bật review đúng lúc.  


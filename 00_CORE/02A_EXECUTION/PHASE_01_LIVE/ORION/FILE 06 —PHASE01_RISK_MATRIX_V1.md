
# ✅ **4. PHASE01_RISK_MATRIX_V1.md**  
*(Ma trận rủi ro chuẩn doanh nghiệp — có mitigation rõ ràng)*

```md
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



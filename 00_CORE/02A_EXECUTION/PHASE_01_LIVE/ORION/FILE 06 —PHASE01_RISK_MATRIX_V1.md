# PHASE01_RISK_MATRIX_V1.md
## Risk Matrix (Impact × Likelihood)

---

# 1. Format risk
```json
{
  "risk_id": "R_01",
  "description": "OCR nhầm dấu trừ thành dấu ngang dài",
  "impact": "high",
  "likelihood": "medium",
  "mitigation": "Token Validator kiểm tra ký tự"
}
```

---

# 2. Bảng Risk chính thức (18 mục)

| ID | Mô tả | Impact | Likelihood | Mitigation |
|----|-------|---------|-------------|-------------|
| R01 | OCR nhầm ký tự | High | Medium | Token validator |
| R02 | Ảnh mờ không detect | High | Medium | Blur-check |
| R03 | Crop mất đáp án | High | Medium | Auto-expand |
| R04 | Sai phân vùng đề | High | Medium | Heuristic |
| R05 | Lệch dòng segmentation | Medium | Medium | Line-score model |
| R06 | Token hóa sai | High | Medium | Symbol-check |
| R07 | Parse công thức fail | High | Low | Grammar fallback |
| R08 | Không đọc được reasoning | Medium | Medium | Step-detector |
| R09 | JSON không hợp lệ | High | Low | Schema validator |
| R10 | Memory leak | High | Low | Batch release |
| R11 | Timeout OCR | Medium | Medium | Retry 2 lần |
| R12 | Sai môn học | Medium | Low | Text classifier |
| R13 | Quá tải hệ thống | High | Medium | Load balancer |
| R14 | Latency cao | Medium | High | Cache + batching |
| R15 | Vùng crop quá lớn | Medium | Low | Area-limit rule |
| R16 | Không generate được error_map | High | Low | Default-fallback |
| R17 | Lỗi không tái hiện được | Medium | Low | Full logging |
| R18 | Reasoning không nối được | Medium | Medium | Step-merge heuristic |

---

# 3. Kết luận
Mọi risk phải được theo dõi bằng dashboard.

SƠ ĐỒ TỔNG THỂ: README & DÒNG TIẾN HÓA

```less
PHASE01_V6.1/
│
├─ README.md
│   │
│   │  (BASELINE – SAFE MODE)
│   │
│   ├─ Mục tiêu:
│   │   - Chạy pipeline thật
│   │   - Đo chất lượng OCR + invariants
│   │   - KHÔNG auto-ok
│   │   - Ưu tiên an toàn, tránh sai
│   │
│   ├─ Kết quả:
│   │   - 10–16 ảnh → 100% UNCERTAIN
│   │   - Routing → 4V10
│   │
│   └─ Kết luận:
│       - Phase01 hoạt động ĐÚNG
│       - Làm lộ bottleneck ở JUDGEMENT
│
├─────────────────────────────────────▶ (TIẾN HÓA)
│
├─ README_PHASE01_5.md
│   │
│   │  (EXTENSION – AUTO-OK MODE)
│   │
│   ├─ Kế thừa từ Phase01:
│   │   - Intake
│   │   - OCR
│   │   - Invariants
│   │   - Logging
│   │
│   ├─ Bổ sung mới:
│   │   - AUTO_OK_GATE
│   │   - SIMPLE_EXPRESSION_DETECT
│   │   - CONFIDENCE_SCORE
│   │
│   ├─ Phân loại ảnh:
│   │   - AUTO_OK        → không lên 4V10
│   │   - NEEDS_REVIEW   → giữ nguyên Phase01
│   │
│   └─ Nguyên tắc:
│       - Không ảnh hưởng Phase01
│       - Chỉ “cho phép thoát sớm”
│       - Sai thì quay về SAFE
│
└─ (TƯƠNG LAI)
    │
    ├─ Phase02 (learning / feedback)
    └─ Phase02_SAFE / Phase02_FAST
```
🔗 SƠ ĐỒ LOGIC PIPELINE (SO SÁNH)
Phase01 (hiện tại)
```css
IMAGE
  ↓
INTAKE
  ↓
OCR
  ↓
INVARIANTS
  ↓
JUDGEMENT  ──> UNCERTAIN
  ↓
ROUTING → 4V10
```
Phase01.5 (mở rộng)

```ojectivec
IMAGE
  ↓
INTAKE
  ↓
OCR
  ↓
INVARIANTS
  ↓
AUTO_OK_GATE ?
   ├─ YES → AUTO_OK → END (KHÔNG 4V10)
   └─ NO
        ↓
     JUDGEMENT
        ↓
     ROUTING → 4V10
```

👉 Phase01 không bị sửa
👉 Phase01.5 chỉ chèn thêm 1 cổng quyết định có điều kiện

🧠 CÁCH README LIÊN KẾT NHAU (CHUẨN DI SẢN)
Trong README.md (Phase01)

Cuối file có đoạn:
```md
## Next step
See: README_PHASE01_5.md  
→ Experimental AUTO-OK extension (non-breaking).

Trong README_PHASE01_5.md

Mở đầu:

# Phase01.5 – AUTO-OK Extension

This document extends Phase01_V6.1.
Phase01 remains the safe baseline and is NOT modified.
🧱 LỢI ÍCH KIẾN TRÚC (RẤT QUAN TRỌNG)

✅ Không AI nào hiểu nhầm Phase01 là “sai”

✅ Phase01.5 có thể:

bật / tắt

rollback

✅ Sau này training AI mới:

đọc Phase01 → hiểu nền

đọc Phase01.5 → hiểu lý do mở AUTO-OK

👉 Đây chính là “di sản kỹ thuật” thầy nói.

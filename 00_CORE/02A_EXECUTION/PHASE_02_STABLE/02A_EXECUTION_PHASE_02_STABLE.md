# 02A — PHASE 02: STABLE SYSTEM (Task 07–20)

## MỤC TIÊU CHUNG
Phase 02 biến hệ thống V10 từ “sống được” → “ổn định và usable”, có thể xử lý 100 ảnh/ngày và không bị sập pipeline.

---

# I. TASK 07 — VISUALIZATION ENGINE V1
## Mục tiêu
- Tạo ảnh overlay hiển thị rõ: bước đúng, bước sai, điểm sai logic.
- Chuẩn hóa màu sắc và layer.

## Thiết kế kỹ thuật
- Layer 1: Bounding Box của từng dòng.
- Layer 2: Công thức đã parse.
- Layer 3: Sai sót (lấy từ ERROR_CATALOG).
- Layer 4: Hướng dẫn sửa lỗi.

---

# II. TASK 08 — REPORT ENGINE V1
## Mục tiêu
Tạo bảng báo cáo bước giải gồm:
- Các bước đúng
- Các lỗi quan trọng
- Mức độ nghiêm trọng
- Điểm gợi ý cải thiện

## Output JSON
```json
{
  "steps": [],
  "errors": [],
  "severity": {},
  "recommendation": ""
}
```

---

# III. TASK 09 — VALIDATION CHECKER
## Mục tiêu
- So sánh reasoning máy → đáp án đúng → đánh giá sai lệch.
- Xác nhận công thức hợp lệ theo RULE_LIBRARY.

---

# IV. TASK 10 — REASONING ALIGNMENT
## Mục tiêu
- Chuẩn hóa cách máy suy luận để không bị dao động giữa các lần chấm.
- Fix các lỗi lặp (pattern-based).

---

# V. TASK 11 — HUMAN REVIEW PANEL (SIMULATED)
## Mục tiêu
- Tạo mô phỏng phản hồi giáo viên cao cấp.
- Dùng ERROR_CATALOG & RULE_LIBRARY.

---

# VI. TASK 12 — LOAD BALANCER (AI MULTI-AGENT)
## Mục tiêu
- Cho phép chia pipeline ra 2–3 agent:
  - OCR Agent
  - Reasoning Agent
  - Assessment Agent

---

# VII. TASK 13 — USER DASHBOARD
Cấu trúc JSON:
```json
{
  "accuracy": 0,
  "error_types": [],
  "time_per_question": 0
}
```

---

# VIII. TASK 14 — BILLING ENGINE
Zerocost nhưng cần theo dõi chi phí:
- Token
- Thời gian xử lý
- Tần suất user

---

# IX. TASK 15 — EVOLUTION ENGINE
- Ghi nhận sai lặp.
- Tự cập nhật RULE_LIBRARY khi được phép.

---

# X. TASK 16 — STUDENT APP PREP
- Chuẩn hóa output để đưa vào app học sinh.

---

# TIÊU CHÍ HOÀN THÀNH PHASE 02
- Overlay đúng 80%
- Report ổn định 75%
- Chấm điểm đúng 65%
- Không crash pipeline
- Reasoning ổn định 80%


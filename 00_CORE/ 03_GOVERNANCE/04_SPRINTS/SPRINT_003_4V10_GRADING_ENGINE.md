# SPRINT 3 – 4V10 GRADING ENGINE (Chấm chắc, không trừ oan)
**Mục tiêu Sprint 3:** biến output “giải đúng” (Sprint 2) thành **chấm điểm có dẫn chứng, multi-page, không trừ oan**.

---

## Vị trí lưu trên GitHub
✅ `V10_SYSTEM/00_CORE/03_GOVERNANCE/04_SPRINTS/SPRINT_003_4V10_GRADING_ENGINE.md`

---

## 1) Deliverables bắt buộc
### D1. Multi-page Logic Buffer (BẢN KHÓA)
- Bắt buộc tạo `logic_buffer` theo trang trước khi chấm  
- Mọi trừ điểm phải có: trang + vị trí + trích yếu ≤ 1 câu

### D2. Evidence-first deductions (BẢN KHÓA)
- Không có evidence → không được trừ  
- Nghi ngờ → REVIEW hoặc HUMANFLAG

### D3. Benchmark 50 bài
- ≥15 bài 2 trang
- ≥10 bài chữ xấu/ảnh mờ (test HumanFlag)
- ≥10 bài “bẫy”: đủ ý nhưng trình bày khác chuẩn

### D4. Điểm trừ nhỏ nhất 0.125
- Bảng lỗi: lỗi_id, rule_id, mức trừ, lý do, evidence_ref

---

## 2) KPI Sprint 3
- False-deduction rate ≤ 2%
- Evidence coverage 100%
- Teacher audit time ≤ 30s/bài
- Consistency: cùng lỗi → cùng mức trừ (±0.125)

---

## 3) Phân vai
- Minh Trí V3: chuẩn hóa chấm + benchmark + ngưỡng PASS/REVIEW/HUMANFLAG
- Trí Tâm V14: thi công prompt, chạy re-test, mở rộng casebook
- Orion: tổng hợp report + scoreboard theo hãng & patch

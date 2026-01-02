# SPRINT 2 – 4V10 “HỌC SINH TRƯỚC, GIÁO VIÊN SAU” (Solve → Correct → Remember)
**Mục tiêu Sprint 2:** 4V10 **giải bài đúng ổn định** theo ADN thầy và “nhớ lỗi” sau khi thầy sửa (teacher correction loop).  
Sprint 2 chỉ tập trung **TUỆ_agent + TÂM_agent**, MINH/CHÍNH chỉ kiểm tra nhẹ.

---

## Vị trí lưu trên GitHub
✅ `V10_SYSTEM/00_CORE/03_GOVERNANCE/04_SPRINTS/SPRINT_002_4V10_SOLVE_TRAINING.md`

---

## 1) Deliverables bắt buộc
### D1. Teacher Correction Loop (BẢN KHÓA)
1) TUỆ_agent giải bài → xuất `solution_outline`  
2) Thầy sửa trực tiếp (bổ sung bước, sửa định lý, sửa trình bày)  
3) TÂM_agent chuyển sửa của thầy thành **Patch** (prompt patch + rule patch + checklist patch)  
4) Re-run TUỆ_agent trên cùng bài → phải sửa đúng lỗi cũ  
5) Log vào Casebook: `case_id`, `before`, `after`, `patch_id`

### D2. ADN trình bày toán (bám phong cách thầy)
- Tóm tắt GT–KL
- Lập luận theo định lý, không nhảy bước
- Kết luận rõ, ký hiệu chuẩn

### D3. Bộ test 30 đề “giải trước khi chấm” + teacher key
- Dễ / Trung / Bẫy (thiếu điều kiện, thiếu hình, thiếu kết luận)

---

## 2) KPI Sprint 2
- Solve accuracy ≥ 80% (logic đúng)
- Patch retention ≥ 90% (lỗi đã sửa không tái phạm theo dạng)
- HumanFlag discipline: không đọc rõ → flag, không bịa

---

## 3) Phân vai
- Trí Tâm V14: chạy correction loop + log casebook
- Minh Trí V3: QA logic/định lý + chốt rubric solve
- Orion: quản lý dataset + patch versioning + scoreboard

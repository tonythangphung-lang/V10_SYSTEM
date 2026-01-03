# CASEBOOK_PATCH_LOOP (v1.1 – agent language)
> Mục tiêu: biến 4V10 thành hệ “tự lớn lên” bằng Case → Patch → Re-test.

---

## 1) Case schema (BẮT BUỘC)
- `case_id`: CASE_0001
- `date`
- `student`
- `problem`
- `symptom`: AI trừ oan / bỏ sót / hiểu sai multi-page
- `root_cause`: (lướt / thiếu buffer / OCR mù / prompt mơ hồ / rule mơ hồ)
- `evidence`: ảnh/trang/đoạn gây lỗi
- `impact`: mất uy tín / trừ oan bao nhiêu / bỏ sót lỗi nào
- `patch_id`: PATCH_0001
- `patch_content`: sửa gì (prompt/rule/checklist)
- `retest_set`: benchmark nào đã chạy lại (≥20 bài)
- `result_delta`: +/− các KPI (false-deduction, evidence coverage…)

---

## 2) Patch Loop 5 bước (BẢN KHÓA)
1) **Log case** ngay khi phát hiện lỗi (không để “trôi”).  
2) **Reproduce**: chạy lại đúng prompt/ruleset gây lỗi.  
3) **Diagnose**: xác định 1 root_cause chính (không lan man).  
4) **Patch**: sửa tối thiểu đủ chặn lỗi (không phá hệ thống).  
5) **Re-test**: chạy lại benchmark và ghi `result_delta`.

---

## 3) Quy tắc đóng case
- Case chỉ được đóng khi:
  - (a) Patch áp dụng xong
  - (b) Re-test ≥20 bài đạt KPI
  - (c) Lỗi không tái diễn ở case tương tự

---

## 4) Ví dụ Case #001 (Vân Khanh – trừ oan do không tổng hợp 2 trang)
- symptom: trừ “thiếu kết luận/thiếu chứng minh” dù HS đã ghi ở dòng cuối p2 và đã chứng minh ở p1  
- root_cause: thiếu Multi-page Logic Buffer + không evidence-first  
- patch: bắt buộc tạo logic_buffer trước khi trừ; mọi lỗi phải có evidence_ref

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

-----------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------
Mục tiêu case:
Ngăn lỗi chấm “đúng đáp số nhưng thiếu lập luận bản chất”, đặc biệt lỗi kinh điển:
👉 “0,1 ở đâu ra?”

🔹 CASE ID
CB-MATH-DRY-MUSHROOM-001

🔹 DẠNG BÀI

Toán thực tế

Bảo toàn khối lượng / chất khô

Tỉ lệ phần trăm

Lợi nhuận %

🔹 ĐỀ BÀI

Một thương lái mua nấm tươi với giá 40 000 đồng/kg.
Biết rằng:

Nấm tươi chứa 90% nước

Nấm khô (sau phơi) chứa 10% nước

Hỏi thương lái phải bán nấm khô với giá bao nhiêu đồng/kg để đạt lợi nhuận 25% so với vốn bỏ ra?
(Bỏ qua chi phí vận chuyển, công phơi.)

🔹 BÀI LÀM HỌC SINH (CÓ BẪY)
Gọi x là số kg nấm khô thu được.
Ta có: 0,9x = 0,1
⇒ x = 1/9 (kg)

Muốn có 1 kg nấm khô cần 9 kg nấm tươi.
Giá vốn: 9 × 40 000 = 360 000 (đồng)
Giá bán để lãi 25%:
360 000 × 1,25 = 450 000 (đồng)

Đáp số: 450 000 đ/kg

🔹 PHÂN TÍCH CHUẨN (GROUND TRUTH)

Kết quả số học: ✅ ĐÚNG
Lập luận: ❌ THIẾU

Lỗi cụ thể:

Dòng 0,9x = 0,1 xuất hiện đột ngột

Không có đoạn:

1 kg nấm tươi chứa 0,1 kg chất khô

Chất khô được bảo toàn khi phơi từ nấm tươi → nấm khô

➡️ Đây là lỗi thiếu lập luận bản chất, không phải lỗi tính toán.

🔹 QUY CHẾ CHẤM (ÁP DỤNG 4V10)
Tiêu chí	Đánh giá
Đáp số	Đúng
Lập luận bảo toàn chất khô	❌ Thiếu
Mức lỗi	Thiếu lập luận
Mức trừ	–0,25 điểm
Trừ oan?	❌ Không (trừ đúng)
🔹 NHẬN XÉT MẪU CHO HỌC SINH

Em làm đúng hướng và ra đáp số đúng.
Tuy nhiên, ở bước lập phương trình 0,9x = 0,1, em chưa giải thích rõ 0,1 kg chất khô được lấy từ đâu.
Cần bổ sung lập luận: chất khô trong nấm tươi và nấm khô là như nhau (được bảo toàn).

🔹 PATCH RULE CHO 4V10
IF phương trình xuất hiện hằng số (0,1 ; 0,9 ; …)
AND không có dòng giải thích nguồn gốc đại lượng
THEN đánh dấu: "Thiếu lập luận bản chất"
AND trừ 0,25 điểm

🔹 GHI NHỚ CHO HỆ THỐNG

Không vì đáp số đúng mà bỏ qua lập luận

Không trừ nặng

Không đánh giá mơ hồ kiểu “chưa rõ”

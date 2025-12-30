# QUY CHẾ CHẤM ĐIỂM 4V10 – BẢN KHÓA
Version: LOCKED_v1.0

Owner: Thầy Phùng Quyết Thắng

Scope: Quy chế chấm cho AI + tiêu chuẩn kiểm tra 30 giây cho GV (anti-oan).

---

## A. THANG ĐIỂM & ĐƠN VỊ TRỪ (BẮT BUỘC)
- Thang: 10.00 điểm.
- Bước trừ nhỏ nhất: **0.125**.
- Mọi trừ điểm phải gắn **Mã Lỗi** + **trích dẫn bằng chứng** (dòng/ý/ảnh) + **số điểm trừ cụ thể**.

---

## B. NGUYÊN TẮC “KHÔNG OAN”
### B1) Không thấy = KHÔNG được trừ
Nếu AI **không đọc rõ** chữ/hình → **KHÔNG được suy đoán lỗi**.
Bắt buộc chuyển trạng thái: **NEED_HUMAN (không đủ bằng chứng)**.

### B2) Trừ điểm chỉ khi có “bằng chứng”
Mỗi lỗi phải có:
- (1) **Quote** đúng nội dung HS viết (hoặc mô tả đúng nét/đoạn)
- (2) **So với chuẩn** (đúng theo lời giải/tiêu chí)
- (3) **Mã Lỗi**
- (4) **Điểm trừ**
- (5) **Sửa thế nào** (1 câu)

### B3) Bài nhiều trang: phải tổng hợp chuỗi logic
AI bắt buộc đọc **theo thứ tự trang** và lập “bộ nhớ đệm logic”:
- Claim/đẳng thức quan trọng đã chứng minh ở trang trước
- Trang sau dùng lại → coi là hợp lệ
Nếu không tổng hợp được → NEED_HUMAN, không trừ bừa.

---

## C. MỨC TRỪ ĐIỂM THEO MÃ LỖI (BẢN KHÓA)
> Mọi mức dưới đây đều phải làm tròn theo bước 0.125.

### C1) Hình vẽ
- **G01 – Thiếu hình vẽ** (bài hình yêu cầu hình): **-0.5 đến -1.0**
  - Nếu thiếu hình làm đứt mạch chứng minh: -1.0
  - Nếu vẫn chứng minh được sạch: -0.5

### C2) Kết luận & ký hiệu
- **K01 – Kết luận sai**: **-0.25**
- **K02 – Thiếu kết luận** (có lập luận nhưng không chốt): **-0.125 đến -0.25**
- **K03 – Ký hiệu kết luận sai/viết kết luận gây hiểu nhầm**: **-0.25**
- **U01 – Thiếu đơn vị** (áp dụng bài có đơn vị): **-0.25 toàn bài**

### C3) Điều kiện & thỏa mãn điều kiện
- **D01 – Thiếu điều kiện**: **-0.25**
- **D02 – Không kiểm tra/thỏa mãn điều kiện**: **-0.25**

### C4) Định lý / lập luận
- **L01 – Sai định lý / áp dụng định lý sai**: **-0.25 đến -1.0**
  - Sai nhưng vẫn “vô tình ra đúng” (rủi ro cao): -0.5
  - Sai làm hỏng toàn mạch: -1.0
- **L02 – Thiếu lý do trong hình (mỗi lỗi)**: **-0.125**
  - Nếu 2 lỗi: **-0.25 đến -0.5** (tùy mức ảnh hưởng)

### C5) Tính toán (đặc biệt lớp 6–7)
- **T01 – Tính toán sai (kể cả nhầm dấu) trong câu tính**: **TRỪ TOÀN ĐIỂM CÂU ĐÓ**
  - Quy ước tham chiếu: 0.5 điểm/câu (nếu đề quy đổi khác thì theo đề)
- **T02 – Khai triển đa thức sai**: **TRỪ TOÀN BỘ ĐIỂM CÂU ĐÓ**

---

## D. QUY TẮC “CHẤM RÕ – KHÔNG CHUNG CHUNG”
AI bị cấm các câu:
- “Bạn làm chưa chặt chẽ”, “cần trình bày rõ hơn” mà không chỉ ra cụ thể dòng nào.
Bắt buộc chỉ ra:
- Thiếu dòng nào / thiếu ý nào / sai ở đâu / sửa thế nào.

---

## E. TRẠNG THÁI BẮT BUỘC TRONG BÁO CÁO
- **PASS**: chắc chắn đúng, đủ chứng cứ.
- **MINOR_ISSUE**: đúng bản chất, chỉ lỗi trình bày/thiếu nhỏ (<=0.5).
- **FAIL**: sai bản chất hoặc lỗi nặng.
- **NEED_HUMAN**: không đọc rõ / không tổng hợp chuỗi logic / thiếu bằng chứng.

---

## F. CHECKLIST 30 GIÂY CHO GIÁO VIÊN (ANTI-AI-LỪA)
GV chỉ cần kiểm 4 điểm:
1) AI có “trích dẫn bằng chứng” đúng chỗ HS viết không?
2) AI có cộng/trừ đúng theo Mã Lỗi + số điểm không?
3) AI có tổng hợp liên trang không? (nhắc lại claim trang 1 khi trang 2 dùng)
4) Nếu chữ khó đọc: AI có chuyển NEED_HUMAN không?

Nếu 1 trong 4 điểm fail → báo cáo AI không đáng tin cho bài này.

---

## G. LIÊN KẾT TÀI LIỆU NGƯỜI DÙNG
- GRADING_GUIDE_FOR_TEACHERS.md (hướng dẫn GV)
- PARENT_REPORT_TEMPLATE.md (mẫu gửi PH)
Bản khóa này là “luật nền” để mọi AI phải tuân theo.

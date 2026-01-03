# QUY_CHẾ_CHẤM_ĐIỂM_4V10 – BẢN KHÓA (v1.1 – dùng “agent”)
> Mục tiêu: chấm **đúng – rõ – không trừ oan**.  
> Quy ước: 4V10 = 4 **agent** (MINH/CHÍNH/TUỆ/TÂM). Mọi agent dùng chung “ngôn ngữ số” và report template.

---

## A. Nguyên tắc bất di bất dịch
1) **Evidence-first**: không có dẫn chứng (vị trí trang/dòng/ý) ⇒ **KHÔNG được trừ**.  
2) **Không đọc được** (mờ/thiếu trang/chữ xấu) ⇒ **HUMANFLAG**, không được đoán.  
3) **Multi-page buffer**: bài 2 trang bắt buộc lập “Bản đồ lập luận” theo trang trước khi chấm.  
4) **Bước trừ nhỏ nhất**: **0.125 điểm** (thang 10).  
5) **Tổng điểm**: không âm; làm tròn theo 0.125.

---

## B. Nhãn trạng thái đầu ra
- **PASS**: đủ đọc + đủ dẫn chứng + chấm theo rule_id rõ ràng.
- **REVIEW**: còn 1–2 chỗ nghi ngờ nhưng có khoanh vùng; GV xem nhanh.
- **HUMANFLAG**: không đọc được/thiếu dữ liệu/không thể kết luận công bằng.

---

## C. Danh mục lỗi & mức trừ (BẢN KHÓA)
> Ghi chú: mức trừ là “khung”; CHÍNH_agent chốt đúng con số theo mức độ ảnh hưởng.

### C1. Trình bày/chuẩn mực
- **C1.1 Thiếu hình vẽ**: **-0.5 → -1.0**
- **C1.2 Thiếu đơn vị** (nếu có đơn vị): **-0.25 toàn bài**
- **C1.3 Bài tìm x thiếu kết luận**: **-0.125 → -0.25**
- **C1.4 Viết ký hiệu/kết luận sai (hình thức)**: **-0.25**
- **C1.5 Thiếu lý do trong hình (2 lỗi)**: **-0.25 → -0.5 toàn bài**
- **C1.6 Chữ quá khó đọc (nhưng vẫn đọc được)**: **-0.25 → -0.5** (khuyến nghị, chỉ dùng khi có bằng chứng “khó theo dõi”)

### C2. Logic/định lý/điều kiện
- **C2.1 Kết luận sai**: **-0.25** (nếu chỉ sai câu chữ, còn bản chất đúng)  
- **C2.2 Sai định lý / áp dụng sai**: **-0.25 → -1.0**  
- **C2.3 Thiếu điều kiện** (ví dụ điều kiện tồn tại, điều kiện áp dụng): **-0.25**  
- **C2.4 Không thỏa mãn điều kiện**: **-0.25**  

### C3. Sai số học/biến đổi (đối với lớp 6–7 / bài phép tính)
- **C3.1 Tính toán sai (dù chỉ nhầm dấu) ở bài phép tính**: **trừ toàn bộ điểm câu đó** (ví dụ 0.5/câu)  
- **C3.2 Khai triển đa thức sai**: **trừ toàn bộ điểm câu đó**  

---

## D. Quy tắc “không trừ oan” (Anti-false-deduction)
1) Nếu HS đã chứng minh ở trang 1, trang 2 chỉ dùng lại ⇒ **không được trừ vì “thiếu”**.  
2) Nếu HS dùng cách khác chuẩn nhưng đúng logic ⇒ **không được trừ** (chỉ trừ trình bày nếu thật sự khó theo dõi).  
3) Nếu nghi ngờ HS thiếu 1–2 dòng nhưng có kết luận & mạch đủ ⇒ **REVIEW**, không trừ ngay.

---

## E. Cách ghi evidence_ref (bắt buộc)
Mỗi lỗi phải có:
- `page`: p1/p2/…
- `where`: mô tả vị trí (góc trái/giữa/dòng cuối…)
- `quote`: trích yếu ≤ 1 câu (không chép dài)
- `why`: vì sao vi phạm rule_id

---

## F. Cách tính điểm (CHÍNH_agent)
- Điểm ban đầu: 10.0
- Trừ theo bảng lỗi (mỗi lỗi ra `deduct=...`)
- Làm tròn về bội số 0.125
- Xuất “Bảng trừ điểm” + “Lý do không trừ thêm”

---

## G. Khi nào phải HUMANFLAG
- Thiếu 1 trang / ảnh cắt mất dữ kiện
- Không nhìn rõ hình vẽ (đặc biệt hình học)
- Chữ/biểu thức không đọc được ở đoạn quyết định kết luận
- Mâu thuẫn nội bộ do OCR/ảnh lỗi (không xác định được đúng sai)

---

## H. CASEBOOK / PATCH LOOP (cơ chế tự lớn lên)
Mỗi lần phát hiện “trừ oan / bỏ sót lỗi” phải tạo 1 case:
- `case_id`: CASE_0001...
- `symptom`: AI trừ oan kiểu gì / bỏ sót gì
- `root_cause`: do lướt / do không tổng hợp đa trang / do OCR mù...
- `patch`: sửa prompt / sửa rule / thêm checklist
- `retest`: chạy lại benchmark (≥20 bài) và ghi delta

> Không có Casebook ⇒ không được gọi là “đã huấn luyện 4V10”.

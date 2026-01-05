📘 CASEBOOK_4V10
CASE_ID: CB-NAM-DRY-001
📌 Tên lỗi

Thiếu lập luận nguồn gốc đại lượng trung gian (0,1 kg chất khô)

1. BỐI CẢNH BÀI TOÁN (Context)

Bài toán: Nấm tươi – nấm khô

Dữ kiện:

Nấm tươi: 90% nước → 10% chất khô

Nấm khô: 10% nước → 90% chất khô

Giá mua nấm tươi: 40.000đ/kg

Yêu cầu: giá bán nấm khô để lãi 25% so với vốn

2. MÔ TẢ LỖI (Error Description)

Học sinh sử dụng phương trình:

0,9x = 0,1

nhưng không hề giải thích:

0,1 là gì?

0,1 lấy từ đâu ra?

Có nêu hay không nêu nguyên lý bảo toàn chất khô?

➡️ Đây là lỗi thiếu lập luận bản chất, không phải lỗi số học.

3. MÃ LỖI 4V10
ERROR_CODE: L02-BK   (Logic thiếu – Bảo toàn khối lượng)
SEVERITY: Medium
CATEGORY: Thiếu lập luận / Thiếu cơ sở suy luận

4. TIÊU CHÍ PHÁT HIỆN LỖI (Detection Rule)

4V10 PHẢI đánh dấu lỗi nếu đồng thời xảy ra:

Học sinh:

Viết phương trình 0,9x = 0,1

❌ Không có câu nào dạng:

“Xét 1 kg nấm tươi…”

“Khối lượng chất khô trong nấm tươi là…”

“Vì chất khô không thay đổi khi phơi…”

AI không được phép suy đoán thay học sinh.

➡️ Không được coi là đã lập luận đầy đủ, dù đáp số đúng.

5. TIÊU CHÍ TRỪ ĐIỂM (Scoring Rule)
Thành phần	Điểm
Hướng giải đúng	✔
Lập luận bảo toàn chất khô	❌
Phương trình có cơ sở	❌

👉 Mức trừ khuyến nghị:

TRỪ 0.5 → 1.0 điểm


(tùy thang điểm bài)

6. VÍ DỤ SAI (FAIL CASE – phải trừ điểm)

“Nấm tươi chứa 90% nước.
Gọi x là khối lượng nấm khô thu được, ta có:
0,9x = 0,1 ⇒ x = 1/9 (kg).”

❌ Sai ở lập luận:

Không nói 0,1 là khối lượng chất khô của 1 kg nấm tươi

Không nêu chất khô được bảo toàn khi phơi

7. VÍ DỤ ĐÚNG (PASS CASE – đủ điểm lập luận)

“Xét 1 kg nấm tươi.
Do nấm tươi chứa 90% nước nên chứa 10% chất khô, tức là 0,1 kg chất khô.
Khi phơi khô, lượng chất khô không đổi.
Trong nấm khô, chất khô chiếm 90%, nên nếu gọi x là khối lượng nấm khô thu được thì:
0,9x = 0,1 ⇒ x = 1/9 (kg).”

✔ Lập luận đầy đủ
✔ Đại lượng 0,1 có nguồn gốc rõ ràng
✔ Được chấp nhận tối đa điểm phần này

8. NHẬN XÉT MẪU (Feedback Template cho HS)

“Em lập phương trình đúng nhưng chưa giải thích rõ 0,1 kg là khối lượng chất khô lấy từ đâu.
Cần nêu rõ: xét 1 kg nấm tươi thì lượng chất khô là 0,1 kg và chất khô được bảo toàn khi phơi.”

9. PROMPT KHÓA – CẤM AI “TỰ BÙ” (MANDATORY LOCK)
[MANDATORY RULE – CASEBOOK CB-NAM-DRY-001]

Khi chấm bài:
- TUYỆT ĐỐI KHÔNG tự suy luận hộ học sinh.
- Nếu học sinh không nêu rõ nguồn gốc đại lượng (ví dụ: 0,1 kg chất khô),
  thì PHẢI coi là thiếu lập luận.
- Không được giả định rằng học sinh “hiểu ngầm” hay “đã biết”.
- Chỉ chấm trên những gì học sinh VIẾT RA.

10. GHI CHÚ HUẤN LUYỆN 4V10

Đây là case lõi để phân biệt:

❌ AI chấm “đáp số là xong”

✅ AI chấm theo tư duy giáo viên thật

Case này bắt buộc bật khi benchmark với:

Gemini

Wizzdom

Các AI chấm bài thị trường

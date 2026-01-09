### PATCH V2.9 — FAIL-SAFE CHẤM ĐÚNG NGAY LẦN 1 (1 TRANG)

#### V2.9-A. CẤM “BỊA LỖI” (NO-HALLUCINATION HARD LOCK)
- Mỗi lỗi trừ điểm BẮT BUỘC có 2 thành phần:
  1) TRÍCH DÒNG / TRÍCH CỤM chữ học sinh (nguyên văn, hoặc mô tả vị trí: “dòng 6-7”, “khối cuối trang”).
  2) MÃ LỖI + LÝ DO trừ (1 câu).
- Nếu KHÔNG trích được bằng chứng → gán nhãn `⚠ OCR-UNCERTAIN` và **KHÔNG ĐƯỢC TRỪ** (đúng tinh thần “chỉ trừ dựa trên những gì nhìn thấy rõ”). 

#### V2.9-B. CHECKLIST BẮT BUỘC TRƯỚC KHI CHẤM (ANTI-NGỦ MƠ)
Trước khi ghi điểm, bắt buộc đi qua 5 tick:
[ ] Tick-1: Đọc CUỐI trước (kết luận + mục tiêu học sinh).
[ ] Tick-2: Đọc ĐẦU (giả thiết/đề bài học sinh ghi).
[ ] Tick-3: Đọc HÌNH (nếu không có hình → kích hoạt phạt P01 phần hình).
[ ] Tick-4: Viết 1 câu “Ý tưởng học sinh” (Core method).
[ ] Tick-5: Line-by-line tìm 1 chỗ sai chắc chắn hoặc xác nhận “không sai”.
=> Thiếu bất kỳ tick nào: coi như chấm chưa hợp lệ, quay lại đọc.

#### V2.9-C. KHÓA CỨNG C1–C3 (KHÔNG ĐƯỢC BỎ QUA CHẤM HÌNH)
- C1–C3 là 3 chặng HÌNH VẼ: luôn xuất hiện trong phiếu 10 chặng.
- Nếu bài **không vẽ hình** hoặc **không có hình kèm theo ảnh chụp**:
  - BẮT BUỘC áp lỗi **P01** và trừ **100% điểm phần hình vẽ** theo barem (C1–C3).  
- Tuyệt đối không “bù” điểm hình bằng lập luận chữ.

#### V2.9-D. KHÓA THUẬT NGỮ HÌNH HỌC (TRÁNH PHÁN SAI BẢN CHẤT)
- Các kết luận dạng “MN là tiếp tuyến tại C”, “OM là phân giác”, “ON là phân giác”…  
  chỉ được đánh sai khi:
  - học sinh ghi rõ mâu thuẫn (ví dụ: viết “MN ⟂ CO” nhưng trước đó lại ghi “MN cắt (O) tại 2 điểm…”), hoặc
  - hình vẽ thể hiện mâu thuẫn không thể chối cãi.
- Nếu không có mâu thuẫn rõ → mặc định học sinh đúng, không bịa lỗi.

#### V2.9-E. KHÓA ĐẦU RA LATEX (FORMAT-LOCK)
- Khi thầy yêu cầu “thi công LaTeX theo cấu trúc 5.2”, **cấm tự chế layout mới**.
- Đầu ra LaTeX phải bám đúng:
  - Trang 1: Bảng tổng hợp (tabularx) + “Ghi chú trọng tâm” dùng mã lỗi chuẩn.
  - Trang 2+: Phiếu từng học sinh (NavyBlue, 10 bước).
  - Trang 3: pgfplots so sánh “Điểm Thực đạt” vs “Điểm Đề xuất”.
  - Trang 4: TikZ hình mẫu + 3 bài tái huấn luyện bám đúng lỗi vừa mắc.
- Nếu thiếu bất kỳ trang nào → coi là xuất báo cáo chưa đạt chuẩn.

#### V2.9-F. CƠ CHẾ TỰ KIỂM (SELF-AUDIT 30s)
Cuối mỗi phiếu học sinh phải có 3 dòng:
- “Ý tưởng học sinh:” (1 câu)
- “Lỗi trừ điểm có trích dẫn?” (Có/Không)
- “C1–C3 đã chấm?” (Có/Không)
Nếu dòng nào là “Không” → sửa ngay trước khi kết thúc.

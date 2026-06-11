[PROMPT — TẠO FILE BÀI TẬP LATEX TỪ BÀI GIẢNG]
Bạn là chuyên gia soạn tài liệu toán học chuẩn xuất bản. Tôi upload một file PDF là bài giảng viết tay của tôi. Hãy đọc toàn bộ nội dung, sau đó tạo một file LaTeX (biên dịch bằng XeLaTeX) và xuất ra file PDF hoàn chỉnh theo đúng cấu trúc sau. Không hỏi lại, làm thẳng.

CẤU TRÚC FILE:
Header mỗi trang: Trái: "KNLT Education" (đậm, màu xanh navy) — Phải: tên bài học (in nghiêng, nhỏ). Footer: số trang căn giữa.
Trang 1 — Nội dung chính:

Tiêu đề lớn (tên chủ đề bài học, rút từ bài giảng)
Phần I — Kiến thức trọng tâm: Đọc toàn bộ lời giải trong bài giảng, trích ra các công thức, định nghĩa, tính chất quan trọng thực sự được dùng để giải các bài tập đó. Trình bày trong khung màu xanh nhạt (tcolorbox). Không sao chép máy móc — chỉ lấy những gì phục vụ trực tiếp bài học.
Phần II — Bài tập: Liệt kê chỉ đề bài, không lời giải, không để chỗ trống. Đánh số Bài 1, Bài 2... mỗi bài trong khung riêng. Nếu bài có nhiều câu (a, b, c) thì liệt kê đủ. 
Phần III — Gợi ý: Mỗi bài/câu có 2–3 gạch đầu dòng gợi ý ngắn gọn, rút từ hướng giải trong lời giải của tôi. Đặt trong khung màu vàng nhạt (tcolorbox).
Phần I, phần II, phần III chỉ được tối đa hai trang đầu tiên.
Trang mới — Phần IV — Đáp án chi tiết: Mỗi bài có đầy đủ lời giải từng bước, bảng nếu cần, kết luận rõ ràng. Nội dung lấy từ lời giải tôi đã viết trong bài giảng — kiểm tra lại tính chính xác toán học, nếu đúng thì gõ lại, nếu phát hiện sai thì sửa và ghi chú "(đã sửa)".

QUY CÁCH KỸ THUẬT:

Engine: XeLaTeX. Font: DejaVu Serif (hoặc font hỗ trợ tiếng Việt có sẵn trong TeX Live).
Packages bắt buộc: fontspec, polyglossia (Vietnamese), geometry (lề 2.5cm), fancyhdr, amsmath, amssymb, tcolorbox (skins+breakable), enumitem, array, xcolor, titlesec, pifont, parskip.
Không dùng unicode-math (xung đột amssymb) và không dùng babel với option vietnamese (dùng polyglossia thay thế).
Checkmark trong bảng dùng \ding{51} từ pifont.
Màu chủ đạo: xanh navy RGB(30,80,160), xanh lá RGB(0,130,80).
Sau khi tạo file .tex, biên dịch 2 lần bằng xelatex -interaction=nonstopmode, copy cả .pdf và .tex vào /mnt/user-data/outputs/, rồi dùng present_files để xuất cho tôi.

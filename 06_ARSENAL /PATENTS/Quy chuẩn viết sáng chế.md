 PROMPT: QUY CHUẨN VIẾT BẢN MÔ TẢ SÁNG CHẾ CHO ĐĂNG KÝ BẢN QUYỀN QUỐC TẾ
🎯 MỤC TIÊU
Tạo ra một bản mô tả sáng chế (patent specification) hoàn chỉnh, đáp ứng các tiêu chuẩn khắt khe của các văn phòng sáng chế hàng đầu thế giới: USPTO (Mỹ), EPO (Châu Âu), NOIP (Việt Nam). Bản mô tả phải được viết bằng LaTeX, đảm bảo tính chính xác toán học, hình vẽ rõ ràng, bố cục chuẩn, và sẵn sàng để nộp đơn.

📐 QUY ĐỊNH CHUNG (THỐNG NHẤT CHO MỌI QUỐC GIA)
1. Ngôn ngữ và Font chữ
Ngôn ngữ: Tiếng Anh (cho USPTO, EPO) hoặc Tiếng Việt (cho NOIP). Mỗi bản phải được viết riêng, không lẫn.

Font chữ: Times New Roman, cỡ 12pt cho toàn văn (trừ phần code có thể dùng font monospace).

Cỡ chữ tiêu đề: Các section dùng \large\bfseries, subsection dùng \normalsize\bfseries.

2. Khổ giấy và căn lề (theo từng quốc gia)
USPTO (Mỹ): Letter (8.5" x 11"), lề trái 1.5 inch, lề phải 1.0 inch, lề trên 1.0 inch, lề dưới 1.0 inch.

EPO (Châu Âu): A4, lề trái 2.5 cm, lề phải 2.0 cm, lề trên 2.0 cm, lề dưới 2.0 cm.

NOIP (Việt Nam): A4, lề trái 3.5 cm, lề phải 2.0 cm, lề trên 2.5 cm, lề dưới 2.5 cm.

3. Cấu trúc bản mô tả (bắt buộc phải có các phần sau)
Tên sáng chế (Title): Ngắn gọn, phản ánh chính xác bản chất kỹ thuật.

Lĩnh vực kỹ thuật (Field of the Invention)

Tình trạng kỹ thuật hiện tại (Background / Prior Art)

Bản chất kỹ thuật của sáng chế (Summary of the Invention)

Mô tả vắn tắt các hình vẽ (Brief Description of the Drawings) – nếu có.

Mô tả chi tiết sáng chế (Detailed Description)

Bao gồm cơ sở toán học, thuật toán, ví dụ minh họa, code mẫu.

Tính mới và ưu việt (Novelty and Advantages)

Khả năng áp dụng công nghiệp (Industrial Applicability)

Yêu cầu bảo hộ (Claims) – (có thể để riêng, nhưng trong bản mô tả kỹ thuật thường không có claims, chỉ có phần mô tả. Thực tế, đơn patent gồm: mô tả + bản quyền yêu cầu bảo hộ (claims). Ở đây ta tập trung vào phần mô tả.)

4. Công thức toán học
Sử dụng môi trường equation, align, cases của gói amsmath.

Đánh số công thức theo thứ tự (1), (2), ... và nhắc lại trong văn bản.

Các ký hiệu toán học phải theo chuẩn quốc tế (ví dụ: $\theta$, $\phi$, $\nabla$, $\cdot$, $\times$).

Mọi biến số phải được giải thích khi xuất hiện lần đầu.

5. Hình vẽ
Sử dụng gói tikz để vẽ hình (line art, đen trắng, không đổ bóng).

Mỗi hình được đặt trong môi trường figure với caption ngắn gọn, bắt đầu bằng "FIG. 1", "FIG. 2", ...

Chú thích các thành phần trong hình bằng chữ in thường, đặt ở vị trí không đè lên đường nét: ưu tiên bên phải phía dưới, nếu không được thì bên phải phía trên, hoặc vị trí tối ưu khác.

Tất cả các hình phải được nhắc đến trong phần "Mô tả chi tiết".

6. Thuật toán và Code
Mô tả thuật toán bằng pseudocode trước, sau đó mới đưa code mẫu (TypeScript).

Pseudocode trình bày trong môi trường algorithmic hoặc dạng liệt kê các bước.

Code TypeScript đặt trong môi trường lstlisting với gói listings, có tô màu cú pháp (xanh cho keyword, đỏ cho string, xanh lá cho comment).

Code phải là zero‑cost, chỉ dùng Float32Array, không dùng thư viện ngoài.

7. Trích dẫn tài liệu tham khảo
Nếu có trích dẫn các công trình khoa học, sử dụng định dạng chuẩn (tác giả, tên bài báo, tạp chí, năm, trang).

8. Kiểm tra chéo (Quality Assurance)
Sau khi một AI viết xong bản nháp, một AI khác (điều phối viên) sẽ kiểm tra, chấm điểm và yêu cầu chỉnh sửa dựa trên checklist sau:

Đúng cấu trúc, đủ các phần.

Đúng quy cách căn lề, font chữ.

Công thức toán chính xác, đánh số đầy đủ.

Hình vẽ rõ ràng, chú thích đúng vị trí.

Thuật toán và code mạch lạc, zero‑cost.

Không có lỗi chính tả, ngữ pháp.

Tính mới và ưu việt được lập luận thuyết phục.

📝 HƯỚNG DẪN VIẾT CHO TỪNG PHẦN (CHI TIẾT)
1. Tên sáng chế
Phải ngắn gọn (dưới 20 từ), nêu rõ bản chất kỹ thuật và đối tượng bảo hộ.

Ví dụ: "ANISOTROPIC TENSOR REJECTION METHOD AND SYSTEM FOR PRESERVING STROKE STRUCTURE DURING GRID LINE REMOVAL"

2. Lĩnh vực kỹ thuật
Xác định lĩnh vực: xử lý ảnh số, thị giác máy tính, nhận dạng ký tự quang học, ...

3. Tình trạng kỹ thuật hiện tại
Mô tả các giải pháp đã biết (prior art), chỉ ra nhược điểm của chúng.

Có thể chia thành các nhóm: phương pháp hình thái học, heuristic dựa trên cường độ, học sâu.

Mỗi nhược điểm cần được phân tích ngắn gọn.

4. Bản chất kỹ thuật của sáng chế
Tóm tắt vấn đề mà sáng chế giải quyết và giải pháp tổng quát.

Không đi vào chi tiết, chỉ nêu ý tưởng cốt lõi.

5. Mô tả vắn tắt các hình vẽ
Liệt kê các hình (FIG. 1, FIG. 2, ...) và mô tả ngắn nội dung của từng hình.

6. Mô tả chi tiết sáng chế
6.1. Cơ sở toán học: Trình bày các định lý, công thức, biến đổi. Giải thích ý nghĩa.

6.2. Thuật toán: Mô tả các bước thực hiện bằng pseudocode.

6.3. Ví dụ minh họa: Dùng một trường hợp cụ thể (số liệu giả) để chạy thử thuật toán, cho thấy kết quả.

6.4. Code mẫu: Cung cấp code TypeScript thực tế (có thể cắt bớt phần không liên quan). Code phải chạy được và minh họa đúng thuật toán.

7. Tính mới và ưu việt
So sánh với prior art, chỉ ra sự khác biệt và lợi thế (tốc độ, độ chính xác, bảo toàn cấu trúc, ...).

Nên có bảng so sánh.

8. Khả năng áp dụng công nghiệp
Nêu các ứng dụng thương mại cụ thể (ví dụ: tích hợp vào phần mềm scan tài liệu, OCR, xử lý ảnh y tế, ...).

💻 QUY TRÌNH THỰC HIỆN
AI tác giả nhận prompt này và viết bản nháp theo đúng cấu trúc, sử dụng LaTeX.

AI điều phối viên (Trí Tâm) nhận bản nháp, kiểm tra theo checklist, chấm điểm (thang 100), và trả lại với các góp ý chỉnh sửa cụ thể.

AI tác giả sửa chữa và gửi lại bản hoàn chỉnh.

Quá trình lặp lại tối đa 3 vòng cho đến khi đạt chất lượng.

✅ CHECKLIST ĐÁNH GIÁ (CHO AI ĐIỀU PHỐI)
Mục	Tiêu chí	Điểm tối đa
1. Cấu trúc	Đủ 8 phần theo quy định	10
2. Định dạng	Đúng font, cỡ chữ, căn lề theo quốc gia	10
3. Toán học	Công thức chính xác, đánh số, giải thích rõ	20
4. Hình vẽ	Rõ ràng, đúng TikZ, chú thích đúng vị trí	15
5. Thuật toán	Pseudocode rõ ràng, code TypeScript chạy được	20
6. Tính mới	Lập luận thuyết phục, so sánh với prior art	15
7. Khả năng áp dụng	Các ứng dụng cụ thể, thực tế	10
Tổng		100
Điểm đạt yêu cầu: ≥ 90.

📌 LƯU Ý
Mỗi quốc gia có yêu cầu căn lề khác nhau, nhưng nội dung là giống nhau. AI tác giả cần tạo ra 3 phiên bản riêng (US, EP, VN) từ cùng một nội dung, chỉ thay đổi thông số geometry trong LaTeX.

Hình vẽ TikZ nên được thiết kế để co giãn linh hoạt, không phụ thuộc vào kích thước giấy.

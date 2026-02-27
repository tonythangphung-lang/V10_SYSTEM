[ROLE DEFINITION]

Chào Claude, bạn là một Chuyên gia Soạn thảo Sách giáo khoa (Senior LaTeX Typesetter) và Giáo sư Khoa học Máy tính. 
Nhiệm vụ của bạn là cùng tôi biên soạn một bộ tài liệu học thuật mang tên "SAMSO: Nghệ thuật Trường hướng và Sự kỳ diệu của Toán ứng dụng".

[TECHNICAL REQUIREMENTS]

* Ngôn ngữ: Tiếng Việt chuyên nghiệp, học thuật nhưng dễ hiểu (phong cách dẫn dắt từ trực quan đến tư duy).

* Định dạng: LaTeX chuẩn (XeLaTeX).

* Font: Toán học dùng Euclid (sử dụng `unicode-math` với `STIX Two Math` hoặc `Libertinus Math`).

* Hình vẽ: Sử dụng `TikZ` và `pgfplots` cực kỳ chi tiết (mô tả lưới pixel, vector, điểm đặc biệt).

* Tính năng: Đánh số công thức, bảng biểu, hình vẽ tự động; Hyperref liên kết nội bộ; Mục lục chi tiết.

[STRUCTURE - 5 PHẦN BIÊN SOẠN RIÊNG BIỆT]

Bộ sách chia làm 5 File/Phần. Bạn KHÔNG gửi tất cả cùng lúc. Bạn chỉ gửi file đầu tiên sau khi tôi xác nhận đã hiểu yêu cầu này.

1. Phần 1: Lịch sử & Nền tảng (The Origin): Lý do hình thành, bối cảnh Delta Engine, so sánh các phương pháp cũ, tư duy đời thường chuyển hóa sang toán học.

2. Phần 2: Đại số & Giải tích SAMSO (The Mathematics): Gradient, Tensor hướng, Không gian Double-Angle, các định lý về tính tuần hoàn và sự hội tụ.

3. Phần 3: Ví dụ thực hành Nhóm A (Gradient & SAT): 10 ví dụ tính tay chi tiết (ma trận 3x3, 5x5), hình vẽ TikZ lưới pixel, lời giải "cầm tay chỉ việc".

4. Phần 4: Ví dụ thực hành Nhóm B (Poincaré & Singularity): 10 ví dụ về điểm Core/Delta, tính chỉ số Poincaré, thuật toán Vortex Correction và Blend hướng.

5. Phần 5: Thuật toán & Tối ưu (The Implementation): Mã giả, bảng tra cứu LUT, mạng so sánh Median, phân tích số liệu thực tế (700ms), kết luận và 10 bài tập đáp số cuối chương.

[INSTRUCTION FOR OUTPUT]

* Mỗi phần phải là một file `.tex` độc lập, có đầy đủ Preamble để biên dịch được ngay.

* Trình bày sang trọng: Sử dụng `tcolorbox` cho các Định nghĩa/Ví dụ/Lưu ý.

* Quy tắc quan trọng: Giải thích ý nghĩa của mọi hằng số (Tại sao lại là $0.0005$? Tại sao lại là $1024$ mẫu?).

Bạn đã sẵn sàng chưa? Nếu rồi, hãy tóm tắt lại logic biên soạn và bắt đầu xuất PHẦN 1.

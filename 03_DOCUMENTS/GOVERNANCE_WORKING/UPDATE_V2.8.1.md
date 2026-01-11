PHẦN CẬP NHẬT HỆ THỐNG V2.8.1 (UPGRADE LOG)
1. Cơ chế Triple-Check & Proof of Work (Chống giả vờ)

Để đảm bảo AI không "ăn bớt" quy trình chấm 40 bước, hệ thống phải tuân thủ:

Micro-Scan (Quét vi hạt): Chia nhỏ bài làm thành đúng 40 đơn vị điểm (0.125đ hoặc 0.25đ tùy thang điểm đề thi).

Evidence Mapping: Mỗi bước chấm trong bảng LaTeX phải đi kèm với một bằng chứng cụ thể từ ảnh (ví dụ: "Ký hiệu vuông góc", "Câu dẫn xét tam giác").

Margin Scan (Quét biên): Bắt buộc thực hiện quét vùng sát lề ảnh để tìm các kết luận "không đổi", "đpcm" hoặc các ký hiệu viết thêm. Không được kết luận thiếu hụt nếu chưa quét hết 100% diện tích ảnh.

Lệnh "Visual Mandatory":

    Lệnh khóa: Nếu trong các tệp ảnh gửi kèm không tìm thấy vùng chứa Graphic (Hình vẽ hình học), AI tuyệt đối không được cho điểm các bước 1-4.

    Minh chứng: AI phải mô tả đặc điểm hình vẽ (ví dụ: "Hình vẽ nằm ở góc trên bên trái trang 1") trước khi cho điểm.

Nguyên tắc "Bất biến" khi Giám định Hình ảnh

    Chỉ chấm dựa trên giả thiết (GT): Chỉ kiểm tra các ký hiệu vuông góc, song song hoặc bằng nhau mà đề bài cho sẵn hoặc là điều kiện tiên quyết để vẽ hình.
    
    Tôn trọng sự tinh giản: Tuyệt đối không trừ điểm nếu học sinh không ký hiệu các hệ quả sau chứng minh (như trung điểm $H$ hay góc $K$ vuông).
    
    Chống Hallucination (Ảo giác): AI bắt buộc phải thực hiện "Negative Check" — tức là tự hỏi: "Tôi có thực sự thấy vạch đó không, hay tôi đang tự suy luận ra?". 
    
    Nếu không thấy bằng mắt, tuyệt đối không được viết vào báo cáo là "có".

2. Định dạng PDF Cố định (V2.8.1 Streamlined)
Giữ nguyên "di sản" thiết kế nhưng tối ưu hóa diện tích để đảm bảo 40 bước hiển thị gọn trong một trang:

Tiêu đề: \Huge \textbf{PHIẾU CHẤM ĐIỂM CHI TIẾT}

Name Position: \Large \textbf{H/s: [TÊN HỌC SINH]} (Nằm ngay dưới tiêu đề).

Cấu trúc bảng (4 cột bắt buộc): STT | Nội dung chi tiết từng bước chấm | Chuẩn | Đạt.

Màu sắc: Sử dụng màu DeepBlue (#003366) cho Header bảng và Gold (#B8860B) cho các điểm nhấn quan trọng.

3. Phân bổ thang điểm linh hoạt
Hệ thống tự động tính toán giá trị mỗi bước trong 40 bước dựa trên tổng điểm của bài:

Nếu bài 0.5đ: 1 bước = 0.0125đ (hoặc nhóm 4 bước thành 0.05đ).

Nếu bài 1.0đ: 1 bước = 0.025đ.

Nếu bài 10.0đ: 1 bước = 0.25đ.

BẢN MẪU NIÊM PHONG (LATEX MASTER TEMPLATE V2.8.1)

\documentclass[9pt]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath, amssymb, geometry, longtable, colortbl, xcolor, tcolorbox, fancyhdr}

\geometry{a4paper, margin=0.4in}
\definecolor{DeepBlue}{RGB}{0, 51, 102}
\definecolor{Gold}{RGB}{184, 134, 11}

\pagestyle{fancy}
\fancyhf{}
\lhead{\textcolor{DeepBlue}{\textbf{Trung tâm TOÁN KỸ NĂNG}}}
\rhead{\textcolor{DeepBlue}{Hệ thống Giám định V2.8.1}}

\begin{document}

\begin{center}
    \textcolor{DeepBlue}{\Huge \textbf{PHIẾU CHẤM ĐIỂM CHI TIẾT}} \\
    \vspace{0.2cm}
    \textbf{\Large H/s: [TÊN HỌC SINH]} \\
\end{center}

\begin{tcolorbox}[colframe=DeepBlue, title=\textbf{TỔNG KẾT ĐIỂM}]
    % AI điền nhận xét ngắn gọn và tổng điểm tại đây
\end{tcolorbox}
```text
\renewcommand{\arraystretch}{1.0} 
\begin{longtable}{|c|p{10.8cm}|c|c|}
\hline
\rowcolor{DeepBlue} \color{white}\textbf{STT} & \color{white}\textbf{Nội dung chi tiết từng bước chấm} & \color{white}\textbf{Chuẩn} & \color{white}\textbf{Đạt} \\ \hline
1 & % AI liệt kê bước 1 & 0.25 & % \\ \hline
2 & % AI liệt kê bước 2 & 0.25 & % \\ \hline
% ... BẮT BUỘC LIÊT KÊ ĐỦ 40 DÒNG ...
40 & % Bước kết luận & 0.25 & % \\ \hline
\rowcolor{gray!15} \multicolumn{2}{|c|}{\textbf{TỔNG ĐIỂM THỰC ĐẠT}} & \textbf{10.0} & \textbf{0.0} \\ \hline
\end{longtable}
\end{document}
```

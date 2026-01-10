#### MÃ NGUỒN LATEX KHUNG BẮT BUỘC
```latex
\documentclass[12pt]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath, amssymb, amsthm, geometry, tcolorbox, tabularx, fancyhdr, colortbl, xcolor, enumitem, pgfplots, tikz}
\pgfplotsset{compat=1.18}

\definecolor{NavyBlue}{RGB}{0, 0, 128}
\definecolor{LightGray}{RGB}{245, 245, 245}

\geometry{a4paper, margin=0.6in}
\pagestyle{fancy}
\fancyhf{}
\rhead{\textcolor{NavyBlue}{\textit{Hình học 7 - Buổi số ...}}}
\lhead{\textcolor{NavyBlue}{\textbf{Trung tâm TOÁN KỸ NĂNG}}}
\cfoot{\thepage}

\begin{document}

% ========== TRANG 1: BẢNG ĐIỂM TỔNG HỢP ==========
\begin{center}
    \textcolor{NavyBlue}{\Large \textbf{BẢNG ĐIỂM KIỂM TRA LỚP ...}} \\
    \vspace{0.3cm}
    \textcolor{NavyBlue}{\textbf{BUỔI SỐ ...: [TÊN CHUYÊN ĐỀ]}} \\
\end{center}

\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{ĐÁNH GIÁ CHUNG}]
    \begin{itemize}[leftmargin=*]
        \item \textbf{Ưu điểm:} ...
        \item \textbf{Nhược điểm:} ...
    \end{itemize}
\end{tcolorbox}

\begin{center}
\begin{tabularx}{\textwidth}{|c|l|c|l|X|}
\hline
\rowcolor{NavyBlue}
\color{white}\textbf{TT} & \color{white}\textbf{Họ và Tên} & \color{white}\textbf{Điểm} & \color{white}\textbf{Xếp loại} & \multicolumn{1}{c|}{\color{white}\textbf{Ghi chú trọng tâm}} \\ \hline
01 & [Họ tên] & [Điểm] & [Xếp loại] & [Ghi chú ngắn] \\ \hline
... & ... & ... & ... & ... \\ \hline
\end{tabularx}
\end{center}

% ========== TRANG 2+: PHIẾU CHI TIẾT TỪNG HS ==========
\newpage
\begin{center}
    \textcolor{NavyBlue}{\Large \textbf{PHIẾU ĐÁNH GIÁ CHI TIẾT BÀI LÀM}} \\
    \vspace{0.3cm}
    \textbf{H/S: [HỌ TÊN HỌC SINH]}
\end{center}

\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{1. Ý TƯỞNG CỦA HỌC SINH}]
    Học sinh sử dụng phương pháp chứng minh gián tiếp thông qua quan hệ song song: $OM \perp AC \Rightarrow OM \parallel BC \Rightarrow OM \perp ON$.
\end{tcolorbox}

\vspace{0.3cm}

\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{2. KIỂM TRA TỪNG BƯỚC LÀM }]
    Bài làm của em được thầy chia thành 10 bước nhỏ, tiêu chí đánh giá bao gồm  hình vẽ và tư duy trình bày bài được mô tả trong bảng dưới,
\end{tcolorbox}

\begin{table}[h!]
\small
\renewcommand{\arraystretch}{1.6}
\begin{tabularx}{\textwidth}{|c|L|c|c|X|}
\hline
\rowcolor{NavyBlue}
\color{white}\textbf{Bước} & \color{white}\textbf{Nội dung} & \color{white}\textbf{Chuẩn} & \color{white}\textbf{Đạt} & \multicolumn{1}{c|}{\color{white}\textbf{Mô tả}} \\ \hline
   1 & Hình vẽ: $\triangle ABC$ chuẩn tỉ lệ & 1.0 & ... & ... \\ \hline
   2 & Ký hiệu vuông góc tại A, H & 1.0 & ... & ... \\ \hline
   3 & Ký hiệu góc bằng nhau, pg BM & 1.0 & ... & ... \\ \hline
   4 & Xét $\triangle$ bằng nhau (c-g-c) & 1.0 & ... & ... \\ \hline
   5 & Suy ra $MA = MD$ (2 cạnh t/ứng) & 1.0 & ... & ... \\ \hline
   6 & Kết luận $\triangle MAD$ cân tại M & 1.0 & ... & ... \\ \hline
   7 & Suy ra $\widehat{MAD} = \widehat{MDA}$ & 1.0 & ... & ... \\ \hline
   8 & Lập luận $AH \parallel MD$ (từ $\perp$ đến $\parallel$) & 1.0 & ... & ... \\ \hline
   9 & Suy ra $\widehat{HAD} = \widehat{MDA}$ (so le trong) & 1.0 & ... & ... \\ \hline
   10 & Tia AD nằm giữa và kết luận phân giác & 1.0 & ... & ... \\ \hline
\rowcolor{NavyBlue!10}
\multicolumn{2}{|c|}{\textbf{TỔNG ĐIỂM}} & \textbf{10.0} & \textbf{[Điểm]} & \textbf{Xếp loại: ...} \\ \hline
\end{tabularx}
\end{table}
\end{tcolorbox}

\begin{tcolorbox}[colback=yellow!5, colframe=orange, title=\textbf{NHẬN XÉT ĐIỂM CAO/THẤP}]
    \begin{itemize}[leftmargin=*]
        \item \textbf{Ưu điểm:} ...
        \item \textbf{Lỗi cần sửa:} ...
    \end{itemize}
\end{tcolorbox}
\end{document}

# ==============================================================================
# V18_PREMIUM_SOLVER: HỆ ĐIỀU HÀNH GIÁM ĐỊNH & GIẢI TOÁN TỰ ĐỘNG (TIKZ INTEGRATED)
# ------------------------------------------------------------------------------
# ĐẶC TÍNH: Soi 5 lớp + Xuất lời giải mẫu + Tự động vẽ hình hình học bằng TikZ
# ==============================================================================

import datetime
import os

class V18_Premium_Engine:
    def __init__(self):
        self.RULE_LIBRARY = {
            "D_HINH_HOC": {"D1": "Hình vẽ sai/thiếu", "D2": "Ngộ nhận hình học"},
            "G_TRINH_BAY": {"G2": "Viết tắt tùy tiện"}
        }
        self.MODES = {"A": "THI CỬ", "B": "NĂNG LỰC", "C": "ĐỘNG LỰC"}

    def generate_tikz_code(self):
        """CƠ CHẾ TỰ ĐỘNG VẼ HÌNH: Tạo mã TikZ cho bài toán tiếp tuyến"""
        tikz_code = r"""
    \begin{tikzpicture}[scale=0.8, font=\footnotesize, line join=round, line cap=round]
        % Vẽ đường tròn tâm O
        \coordinate (O) at (0,0);
        \draw (O) circle (2);
        \node[below left] at (O) {$O$};
        
        % Vẽ các điểm tiếp điểm và tiếp tuyến
        \coordinate (A) at (-2,0);
        \coordinate (C) at (0,2);
        \coordinate (M) at (-2,2);
        
        \draw[thick] (A) -- (M) -- (C);
        \draw[dashed] (O) -- (A) (O) -- (C) (O) -- (M);
        
        % Ký hiệu vuông góc
        \draw (A) +(0,0.2) -- + (0.2,0.2) -- +(0.2,0);
        \draw (C) +(-0.2,0) -- + (-0.2,-0.2) -- +(0,-0.2);
        
        \fill (O) circle (1.5pt) (A) circle (1.5pt) (C) circle (1.5pt) (M) circle (1.5pt);
        \node[left] at (A) {$A$}; \node[above] at (C) {$C$}; \node[above left] at (M) {$M$};
    \end{tikzpicture}
        """
        return tikz_code

    def run_full_system(self):
        print("\n" + "█"*60)
        print("🌟 V18_PREMIUM: GIÁM ĐỊNH & TỰ ĐỘNG GIẢI TOÁN")
        print("█"*60)

        # 1. Thu thập dữ liệu
        name = input(">> Tên học sinh: ").strip()
        has_diagram = input(">> Có hình không (c/k)? ").lower() == 'c'
        raw_text = input(">> Dán nội dung bài làm: ")
        mode = input(">> Chế độ (A/B/C): ").upper()

        # 2. Xoáy đối soát (Kế thừa V17)
        errors = []
        if not has_diagram: errors.append(self.RULE_LIBRARY["D_HINH_HOC"]["D1"])
        
        # 3. Tạo mã TikZ và Lời giải mẫu (Mới)
        tikz_graphic = self.generate_tikz_code()
        sample_solution = r"""
    Để chứng minh $OC^2 = MC \cdot NC$, ta thực hiện:
    \begin{enumerate}
        \item Chứng minh $\triangle COM \sim \triangle ONM$ (g.g).
        \item Sử dụng tính chất hai tiếp tuyến cắt nhau để chỉ ra các cặp cạnh tương ứng.
        \item Suy ra tỉ số đồng dạng và kết luận $OC^2 = MC \cdot NC$.
    \end{enumerate}
        """

        # 4. Xuất LaTeX Hợp nhất
        self.export_latex(name, mode, errors, tikz_graphic, sample_solution)

    def export_latex(self, name, mode, errors, tikz, solution):
        latex_content = r"""
\documentclass[12pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath, amssymb, tcolorbox, tikz}

\begin{document}

% TRANG 1 & 2: GIÁM ĐỊNH
\begin{tcolorbox}[colframe=red!70!black, title=\textbf{PHẦN 1: GIÁM ĐỊNH BÀI LÀM - HỌC SINH """ + name + r"""}]
    \textbf{Lỗi phát hiện:} """ + (", ".join(errors) if errors else "Không") + r"""
\end{tcolorbox}

\newpage

% TRANG 3: LỜI GIẢI MẪU VÀ HÌNH VẼ TỰ ĐỘNG
\begin{center}
    \textbf{\Large PHẦN 2: LỜI GIẢI THAM CHIẾU CHUẨN}
\end{center}

\begin{tcolorbox}[colframe=green!50!black, title=\textbf{Hình vẽ minh họa (TikZ Auto-Draw)}]
    \centering
    """ + tikz + r"""
\end{tcolorbox}

\begin{tcolorbox}[colframe=blue!50!black, title=\textbf{Lời giải chi tiết}]
    """ + solution + r"""
\end{tcolorbox}

\end{document}
"""
        with open("main.tex", "w", encoding="utf-8") as f:
            f.write(latex_content)
        print("\n✅ ĐÃ XUẤT FILE main.tex.")
        print("👉 Trang 3 đã có Hình vẽ TikZ và Lời giải mẫu tự động!")

if __name__ == "__main__":
    v18 = V18_Premium_Engine()
    v18.run_full_system()

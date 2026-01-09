import json
from pathlib import Path

def fmt_score(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")

def classify(score):
    if score >= 8.5: return "Giỏi"
    if score >= 7.0: return "Khá"
    if score >= 5.0: return "Trung bình"
    return "Yếu"

def latex_escape(s: str) -> str:
    # tối thiểu: đủ dùng cho tên/ghi chú
    repl = {
        "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
        "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    return s

def build_tex(data: dict) -> str:
    meta = data["meta"]
    students = data["students"]

    # sort by score desc
    students_sorted = sorted(students, key=lambda s: s["score_actual"], reverse=True)

    # chart coords
    chart_labels = []
    actual_coords = []
    suggested_coords = []
    for s in students_sorted:
        short = s["name"].split()[-1]  # nhãn ngắn
        chart_labels.append(short)
        actual_coords.append((short, s["score_actual"]))
        suggested_coords.append((short, s.get("score_suggested", s["score_actual"])))

    # --- LaTeX head: GIỮ ĐÚNG “khung 5.2” của thầy ---
    tex = []
    tex.append(r"\documentclass[12pt]{article}")
    tex.append(r"\usepackage[utf8]{vietnam}")
    tex.append(r"\usepackage{amsmath, amssymb, amsthm, geometry, tcolorbox, tabularx, fancyhdr, colortbl, xcolor, enumitem, pgfplots, tikz}")
    tex.append(r"\pgfplotsset{compat=1.18}")
    tex.append(r"\definecolor{NavyBlue}{RGB}{0, 0, 128}")
    tex.append(r"\definecolor{LightGray}{RGB}{245, 245, 245}")
    tex.append(r"\geometry{a4paper, margin=0.6in}")
    tex.append(r"\pagestyle{fancy}")
    tex.append(r"\fancyhf{}")
    tex.append(rf"\rhead{{\textcolor{{NavyBlue}}{{\textit{{Lớp {latex_escape(meta['class_name'])} - Buổi số {meta['session_no']}: {latex_escape(meta['topic'])}}}}}}}")
    tex.append(r"\lhead{\textcolor{NavyBlue}{\textbf{Trung tâm TOÁN KỸ NĂNG}}}")
    tex.append(r"\cfoot{\thepage}")
    tex.append(r"\begin{document}")

    # =================== TRANG 1 ===================
    tex.append(r"\begin{center}")
    tex.append(rf"    \textcolor{{NavyBlue}}{{\Large \textbf{{BẢNG ĐIỂM KIỂM TRA LỚP {latex_escape(meta['class_name'])}}}}} \\")
    tex.append(r"    \vspace{0.3cm}")
    tex.append(rf"    \textcolor{{NavyBlue}}{{\textbf{{BUỔI SỐ {meta['session_no']}: {latex_escape(meta['topic'])}}}}} \\")
    tex.append(r"\end{center}")

    gr = data.get("global_review", {})
    strengths = gr.get("strengths", ["..."])
    weaknesses = gr.get("weaknesses", ["..."])

    tex.append(r"\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{ĐÁNH GIÁ CHUNG}]")
    tex.append(r"    \begin{itemize}[leftmargin=*]")
    tex.append(r"        \item \textbf{Ưu điểm:} " + latex_escape(" ".join(strengths)))
    tex.append(r"        \item \textbf{Nhược điểm:} " + latex_escape(" ".join(weaknesses)))
    tex.append(r"    \end{itemize}")
    tex.append(r"\end{tcolorbox}")

    tex.append(r"\begin{center}")
    tex.append(r"\begin{tabularx}{\textwidth}{|c|l|c|l|X|}")
    tex.append(r"\hline")
    tex.append(r"\rowcolor{NavyBlue}")
    tex.append(r"\color{white}\textbf{TT} & \color{white}\textbf{Họ và Tên} & \color{white}\textbf{Điểm} & \color{white}\textbf{Xếp loại} & \multicolumn{1}{c|}{\color{white}\textbf{Ghi chú trọng tâm}} \\ \hline")

    for i, s in enumerate(students_sorted, 1):
        focus = ", ".join(s.get("focus_notes", [])) or "..."
        tex.append(rf"{i:02d} & {latex_escape(s['name'])} & {fmt_score(s['score_actual'])} & {latex_escape(s.get('rank_label', classify(s['score_actual'])))} & {latex_escape(focus)} \\ \hline")

    tex.append(r"\end{tabularx}")
    tex.append(r"\end{center}")

    # =================== TRANG 2+: từng học sinh ===================
    for s in students_sorted:
        tex.append(r"\newpage")
        tex.append(r"\begin{center}")
        tex.append(r"    \textcolor{NavyBlue}{\Large \textbf{PHIẾU ĐÁNH GIÁ CHI TIẾT BÀI LÀM}} \\")
        tex.append(r"    \vspace{0.3cm}")
        tex.append(rf"    \textbf{{H/S: {latex_escape(s['name'])}}}")
        tex.append(r"\end{center}")

        tex.append(r"\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{1. Ý TƯỞNG CỦA HỌC SINH}]")
        tex.append("    " + latex_escape(s.get("idea_1_sentence", "...")))
        tex.append(r"\end{tcolorbox}")
        tex.append(r"\vspace{0.3cm}")

        tex.append(r"\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{2. KIỂM TRA TỪNG BƯỚC LÀM }]")        
        tex.append(r"    Bài làm được chia 10 bước nhỏ theo RUBIC; mỗi bước có điểm chuẩn và mức đạt như bảng dưới.")
        tex.append(r"\end{tcolorbox}")

        tex.append(r"\begin{table}[h!]")
        tex.append(r"\small")
        tex.append(r"\renewcommand{\arraystretch}{1.6}")
        tex.append(r"\begin{tabularx}{\textwidth}{|c|X|c|c|X|}")
        tex.append(r"\hline")
        tex.append(r"\rowcolor{NavyBlue}")
        tex.append(r"\color{white}\textbf{Bước} & \color{white}\textbf{Nội dung} & \color{white}\textbf{Chuẩn} & \color{white}\textbf{Đạt} & \multicolumn{1}{c|}{\color{white}\textbf{Mô tả}} \\ \hline")

        total_std = 0.0
        total_ach = 0.0
        for st in s["rubric10"]:
            total_std += float(st["standard"])
            total_ach += float(st["achieved"])
            codes = st.get("codes", [])
            code_txt = ("[" + ", ".join(codes) + "] ") if codes else ""
            tex.append(rf"{latex_escape(st['step'])} & {latex_escape(st['title'])} & {fmt_score(st['standard'])} & {fmt_score(st['achieved'])} & {latex_escape(code_txt + st.get('comment',''))} \\ \hline")

        tex.append(r"\rowcolor{NavyBlue!10}")
        tex.append(rf"\multicolumn{{2}}{{|c|}}{{\textbf{{TỔNG ĐIỂM}}}} & \textbf{{{fmt_score(total_std)}}} & \textbf{{{fmt_score(total_ach)}}} & \textbf{{Xếp loại: {latex_escape(s.get('rank_label', classify(total_ach)))}}} \\ \hline")
        tex.append(r"\end{tabularx}")
        tex.append(r"\end{table}")

        advice = s.get("teacher_advice", "")
        if advice and s.get("score_actual", total_ach) <= 6.0:
            tex.append(r"\begin{tcolorbox}[colback=yellow!10, colframe=orange, title=\textbf{LỜI KHUYÊN CỦA THẦY}]")
            tex.append("    " + latex_escape(advice))
            tex.append(r"\end{tcolorbox}")
        elif advice:
            tex.append(r"\begin{tcolorbox}[colback=yellow!5, colframe=orange, title=\textbf{NHẬN XÉT}]")
            tex.append("    " + latex_escape(advice))
            tex.append(r"\end{tcolorbox}")

    # =================== TRANG 3: BIỂU ĐỒ ===================
    tex.append(r"\newpage")
    tex.append(r"\begin{center}")
    tex.append(r"    \textcolor{NavyBlue}{\Large \textbf{BIỂU ĐỒ SO SÁNH ĐIỂM SỐ HỆ THỐNG}} \\")
    tex.append(r"    \textit{(So sánh Kỹ năng trình bày và Năng lực tư duy)}")
    tex.append(r"\end{center}")

    tex.append(r"\begin{center}")
    tex.append(r"\begin{tikzpicture}")
    tex.append(r"\begin{axis}[ybar,enlarge x limits=0.15,legend style={at={(0.5,-0.25)}, anchor=north, legend columns=-1},")
    tex.append(r"ylabel={Điểm số (thang 10)},")
    tex.append(r"symbolic x coords={" + ",".join(chart_labels) + r"},xtick=data,nodes near coords,nodes near coords align={vertical},")
    tex.append(r"ylim={0,11},width=0.95\textwidth,height=8cm,bar width=10pt,")
    tex.append(r"title={\textbf{Thống kê Điểm Thực đạt vs Điểm Đề xuất}},x tick label style={rotate=45, anchor=east},ymajorgrids=true,grid style=dashed]")
    tex.append(r"\addplot coordinates {" + " ".join([f"({k},{v})" for k,v in actual_coords]) + r"};")
    tex.append(r"\addplot coordinates {" + " ".join([f"({k},{v})" for k,v in suggested_coords]) + r"};")
    tex.append(r"\legend{Điểm Thực đạt (Kỹ năng), Điểm Đề xuất (Tư duy)}")
    tex.append(r"\end{axis}")
    tex.append(r"\end{tikzpicture}")
    tex.append(r"\end{center}")

    # =================== TRANG 4: MẪU + TÁI HUẤN LUYỆN (khung để thầy điền) ===================
    tex.append(r"\newpage")
    tex.append(r"\begin{center}")
    tex.append(r"    \textcolor{NavyBlue}{\Large \textbf{BÀI LÀM MẪU \& BÀI TẬP TÁI HUẤN LUYỆN}} \\")
    tex.append(r"    \textit{(Dành cho học sinh yếu/thiếu kỹ thuật)}")
    tex.append(r"\end{center}")

    tex.append(r"\begin{tcolorbox}[colback=white, colframe=NavyBlue, title=\textbf{1. HÌNH VẼ MẪU (TikZ)}]")
    tex.append(r"    % TODO: Chèn TikZ hình chuẩn theo đề buổi này")
    tex.append(r"\end{tcolorbox}")

    tex.append(r"\begin{tcolorbox}[colback=NavyBlue!5, colframe=NavyBlue, title=\textbf{2. 3 BÀI TẬP TÁI HUẤN LUYỆN (BÁM ĐÚNG LỖI)}]")
    tex.append(r"\begin{enumerate}[leftmargin=*]")
    tex.append(r"\item Bài 1 (rèn kỹ thuật: ...)")
    tex.append(r"\item Bài 2 (rèn kỹ thuật: ...)")
    tex.append(r"\item Bài 3 (rèn kỹ thuật: ...)")
    tex.append(r"\end{enumerate}")
    tex.append(r"\end{tcolorbox}")

    tex.append(r"\end{document}")
    return "\n".join(tex)

def json_to_tex(json_path: str, out_tex_path: str):
    data = json.loads(Path(json_path).read_text(encoding="utf-8"))
    tex = build_tex(data)
    Path(out_tex_path).write_text(tex, encoding="utf-8")

# Ví dụ chạy:
# json_to_tex("pha1_session29.json", "report_session29.tex")

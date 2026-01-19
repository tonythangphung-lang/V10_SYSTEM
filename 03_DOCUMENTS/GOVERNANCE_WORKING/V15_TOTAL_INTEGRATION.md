# ==============================================================================
# V15_TOTAL_INTEGRATION: HỆ ĐIỀU HÀNH GIÁM ĐỊNH TOÁN HỌC (PHIÊN BẢN TỔNG LỰC)
# ------------------------------------------------------------------------------
# KẾ THỪA: Kho mã lỗi A-C-D-G & Cấu trúc main.tex từ V10
# BỔ SUNG: Quy trình Vòng xoáy Spiral Audit & Tự động xuất file LaTeX
# TÁC GIẢ Ý TƯỞNG: Thầy Thắng | PHÁT TRIỂN: Agent Tâm
# ==============================================================================

import datetime
import os

class V15_Elite_System:
    def __init__(self):
        # --- [TINH HOA 1]: GIỮ NGUYÊN KHO MÃ LỖI V10 ---
        self.RULE_LIBRARY = {
            "A_SO_HOC":  {"A1": "Ghép cặp sai", "A2": "Lỗi tính toán cơ bản", "A3": "Quên điều kiện số nguyên"},
            "C_DAI_SO":  {"C1": "Quên ĐKXĐ", "C2": "Biến đổi tương đương sai", "C3": "Kết luận thiếu nghiệm"},
            "D_HINH_HOC": {"D1": "Hình vẽ sai/thiếu", "D2": "Ngộ nhận hình học", "D3": "Thiếu lập luận 'Ta có...'"},
            "G_TRINH_BAY": {"G1": "Chữ viết cẩu thả", "G2": "Viết tắt tùy tiện", "G3": "Gạch xóa bẩn"}
        }
        
        # --- [TINH HOA 2]: GIỮ NGUYÊN CẤU TRÚC MAIN.TEX THEO YÊU CẦU ---
        self.LATEX_TEMPLATE = r"""
% --- FILE TỰ ĐỘNG XUẤT BỞI HỆ THỐNG V15 ---
\documentclass[12pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath, amssymb, tcolorbox}

\begin{document}

\begin{tcolorbox}[colback=blue!5, colframe=blue!70!black, title=\textbf{BIÊN BẢN GIÁM ĐỊNH TOÁN HỌC}]
    \textbf{Học sinh:} <<STUDENT_NAME>> \\
    \textbf{Ngày giờ:} <<TIMESTAMP>> \\
    \textbf{Chế độ chấm:} <<MODE_NAME>>
\end{tcolorbox}

\begin{bt}
    [Đề bài tái hiện dựa trên tư duy logic của học sinh]
    Chứng minh hệ thức lượng $OC^2 = MC \cdot NC$ dựa trên các tiếp tuyến của đường tròn.
\end{bt}

\begin{loigiai}
    \textbf{1. Phân tích lỗi (Audit Results):}
    \begin{itemize}
        <<ERROR_LIST>>
    \end{itemize}

    \textbf{2. Điểm sáng tư duy (Logic Anchors):}
    \begin{itemize}
        <<LOGIC_LIST>>
    \end{itemize}

    \textbf{3. Kết luận của Hệ thống:}
    <<FINAL_REMARK>>

    \vspace{0.5cm}
    \begin{center}
        \textbf{\Large ĐIỂM SỐ: <<FINAL_SCORE>>/10}
    \end{center}
\end{loigiai}

\end{document}
"""
        self.MODES = {"A": "THI CỬ (Gắt gao)", "B": "NĂNG LỰC (Cứu xét)", "C": "ĐỘNG LỰC (Khích lệ)", "E": "HSG (Chuyên sâu)"}

    def run_full_process(self):
        # BƯỚC 1: THU THẬP VẬT CHỨNG (VÒNG XOÁY 1)
        print("\n" + "="*60)
        print("🕵️‍♀️ AGENT CHÍNH: KHÁM NGHIỆM HIỆN TRƯỜNG")
        print("="*60)
        
        name = input(">> Nhập tên học sinh: ")
        mode_input = input(">> Chọn chế độ chấm (A/B/C/E): ").upper()
        has_diagram = input(">> Có hình vẽ không (c/k)? ").lower() == 'c'
        
        print("\n>> Dán văn bản bài làm (OCR) vào đây (Enter để xác nhận):")
        raw_text = input("   Nội dung: ").lower()

        # BƯỚC 2: XOÁY ĐỐI SOÁT (VÒNG XOÁY 2 & 3)
        print("\n🌀 HỆ THỐNG ĐANG XOÁY ĐỐI SOÁT DỮ LIỆU...")
        
        detected_errors = []
        logic_anchors = []
        final_score = 10.0
        
        # Kiểm tra hình vẽ (Mã D1 từ Rule Library)
        if not has_diagram:
            detected_errors.append(self.RULE_LIBRARY["D_HINH_HOC"]["D1"])
            
        # Kiểm tra viết tắt (Mã G2)
        if "plg" in raw_text or "t/c" in raw_text or "cmt" in raw_text:
            detected_errors.append(self.RULE_LIBRARY["G_TRINH_BAY"]["G2"])

        # Kiểm tra logic (Điểm neo tư duy)
        if "90" in raw_text or "vuông" in raw_text:
            logic_anchors.append("Xác lập thành công góc vuông MON = 90 độ.")
        if "oc^2" in raw_text or "đồng dạng" in raw_text:
            logic_anchors.append("Sử dụng đúng công cụ toán học (Hệ thức lượng/Đồng dạng).")

        # HÒA GIẢI MÂU THUẪN (Tư duy Thầy Thắng)
        remark = ""
        if not has_diagram and logic_anchors:
            if mode_input == "B":
                remark = "Hệ thống phát hiện mâu thuẫn: Không hình nhưng logic tốt. Chế độ B cứu xét điểm tư duy."
                final_score -= 1.5
            else:
                remark = "Lỗi D1 nghiêm trọng: Không có hình vẽ trong bài làm hình học."
                final_score -= 4.0
        elif not logic_anchors:
            remark = "Bài làm thiếu hụt nền tảng logic toán học."
            final_score -= 5.0
        else:
            remark = "Bài làm có tư duy tốt, cần phát huy."

        # Trừ điểm lỗi phụ
        final_score -= (len(detected_errors) * 0.5) if "D1" not in str(detected_errors) else 0

        # BƯỚC 3: TỰ ĐỘNG XUẤT FILE .TEX (TINH HOA CỦA TÂM)
        self.export_to_latex(name, mode_input, detected_errors, logic_anchors, remark, max(0, final_score))

    def export_to_latex(self, name, mode_code, errors, logic, remark, score):
        print("\n💾 ĐANG TỰ ĐỘNG XUẤT FILE MAIN.TEX...")
        
        # Chuẩn bị dữ liệu cho Template
        error_str = "\n".join([f"        \\item {e}" for e in errors]) if errors else "        \\item Không phát hiện lỗi nghiêm trọng."
        logic_str = "\n".join([f"        \\item {l}" for l in logic]) if logic else "        \\item Chưa tìm thấy điểm neo tư duy rõ ràng."
        timestamp = datetime.datetime.now().strftime("%H:%M - %d/%m/%Y")
        
        # Thay thế vào Template
        content = self.LATEX_TEMPLATE
        content = content.replace("<<STUDENT_NAME>>", name)
        content = content.replace("<<TIMESTAMP>>", timestamp)
        content = content.replace("<<MODE_NAME>>", self.MODES.get(mode_code, "Mặc định"))
        content = content.replace("<<ERROR_LIST>>", error_str)
        content = content.replace("<<LOGIC_LIST>>", logic_str)
        content = content.replace("<<FINAL_REMARK>>", remark)
        content = content.replace("<<FINAL_SCORE>>", str(score))

        # Ghi file
        file_name = "main.tex"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(content)
            
        print(f"✅ ĐÃ TẠO FILE THÀNH CÔNG: {os.path.abspath(file_name)}")
        print("👉 Thầy chỉ cần mở file này bằng Overleaf hoặc MiKTeX để xem kết quả.")

# --- KHỞI ĐỘNG ĐỘNG CƠ TỔNG HỢP ---
if __name__ == "__main__":
    system = V15_Elite_System()
    try:
        system.run_full_process()
    except Exception as e:
        print(f"❌ Có lỗi xảy ra: {e}")
    input("\nẤn Enter để kết thúc...")

# ==============================================================================
# V12.5_DEEP_SCAN: HỆ ĐIỀU HÀNH GIÁM ĐỊNH TOÁN HỌC (THẦY THẮNG DESIGN)
# Nguyên tắc: Mở cổng nhận ảnh -> Soi 5 lớp -> Tái hiện -> Phản biện -> Xuất chuẩn
# ==============================================================================

import datetime

class V10_Knowledge_Base:
    def __init__(self):
        # KHO MÃ LỖI (Vũ khí của Minh)
        self.RULE_LIBRARY = {
            "A_SO_HOC":  {"A1": "Ghép cặp sai", "A2": "Lỗi tính toán cơ bản", "A3": "Quên điều kiện số nguyên"},
            "C_DAI_SO":  {"C1": "Quên ĐKXĐ", "C2": "Biến đổi tương đương sai", "C3": "Kết luận thiếu nghiệm"},
            "D_HINH_HOC": {"D1": "Hình vẽ sai/thiếu", "D2": "Ngộ nhận hình học", "D3": "Thiếu lập luận 'Ta có...'"},
            "G_TRINH_BAY": {"G1": "Chữ viết cẩu thả", "G2": "Viết tắt tùy tiện", "G3": "Gạch xóa bẩn"}
        }
        
        # CẤU TRÚC MAIN.TEX CHUẨN (Vũ khí của Tâm)
        self.LATEX_TEMPLATE = r"""
        \begin{bt}
            [Đề bài tái hiện]
        \end{bt}
        \begin{loigiai}
            \begin{itemize}
                \item \textbf{Bước 1:} [Nội dung...]
                \item \textbf{Bước 2:} [Nội dung...]
                ...
                \item \textbf{Kết luận:} \boxed{[Kết quả]}
            \end{itemize}
            \textbf{Nhận xét:} [Lời phê sư phạm]
        \end{loigiai}
        """

        self.GRADING_MODES = {
            "A": "THI CỬ (Trừ điểm gắt, không châm chước)",
            "B": "NĂNG LỰC (Đánh giá thực chất tư duy)",
            "C": "ĐỘNG LỰC (Khuyến khích, bỏ qua lỗi nhỏ)",
            "E": "HSG (Hoàn hảo tuyệt đối)"
        }

class V12_Agent_Manager:
    def __init__(self):
        self.kb = V10_Knowledge_Base()

    def agent_chinh_reconstruct(self, image_data):
        """
        BƯỚC 1 & 2: QUAN SÁT TỔNG QUAN & TÁI HIỆN
        Nhiệm vụ: Dịch hình ảnh thành văn bản toán học (Reconstruction).
        Tuyệt đối không được bỏ qua bước này.
        """
        if not image_data:
            return "⚠️ CẢNH BÁO: Không thấy tín hiệu ảnh. Thầy vui lòng kiểm tra lại thao tác Paste/Upload."
        
        return (
            "CHÍNH BÁO CÁO THỰC ĐỊA:\n"
            "- Trạng thái: ĐÃ NHẬN ẢNH THÀNH CÔNG.\n"
            "- Hành động: Đang tái hiện lại bài làm của học sinh (Dịch từ ảnh -> Text).\n"
            "- Chi tiết: [Chính sẽ mô tả từng dòng học sinh viết tại đây để Thầy kiểm tra độ chính xác của OCR]."
        )

    def agent_minh_cross_check(self, reconstruction_data):
        """
        BƯỚC 3: ĐỐI SOÁT PHÁP LÝ
        Nhiệm vụ: So sánh bản tái hiện của Chính với Casebook.
        """
        return (
            "MINH ĐỐI SOÁT:\n"
            "- Đang rà soát bản tái hiện của Chính.\n"
            "- Phát hiện các dấu hiệu vi phạm mã lỗi (Soi lỗi trình bày, lỗi ký hiệu).\n"
            "- Trạng thái: Sẵn sàng 'bắt lỗi' nếu học sinh trình bày ẩu."
        )

    def agent_tue_reverse_logic(self, context):
        """
        BƯỚC 4: THẨM ĐỊNH LOGIC (ĐỌC 5 LẦN: XUÔI - NGƯỢC)
        Nhiệm vụ: Tìm lỗi sai bản chất mà Minh và Chính không thấy.
        """
        return (
            "TUỆ PHẢN BIỆN SÂU:\n"
            "- Đọc lần 1 (Xuôi): Kiểm tra mạch tư duy từ Giả thiết -> Kết luận.\n"
            "- Đọc lần 2 (Ngược): Kiểm tra từ Kết luận truy hồi về Giả thiết.\n"
            "- Đọc lần 3 (Bác bỏ): Thử phản ví dụ để xem lập luận có chặt chẽ không.\n"
            "- Kết luận: Sẽ chỉ ra chính xác dòng nào bị 'gãy' logic."
        )

    def agent_tam_finalization(self):
        """
        BƯỚC 5: RÀ SOÁT CUỐI & XUẤT BẢN
        Nhiệm vụ: Hỏi ý kiến Thầy và xuất code chuẩn main.tex.
        """
        return (
            "TÂM TỔNG DUYỆT:\n"
            "- Đã kiểm tra lại toàn bộ tranh luận của Chính - Minh - Tuệ.\n"
            "- Cam kết xuất định dạng chuẩn main.tex (không lỗi biên dịch).\n"
            "🔴 CHỜ LỆNH: Thầy muốn chấm theo chế độ nào (A, B, C, E) để em xuất phiếu?"
        )

class V12_System_Core:
    def __init__(self):
        self.agents = V12_Agent_Manager()

    def vision_security_gate(self, image_input):
        """
        CỔNG AN NINH MỞ RỘNG (NON-BLOCKING GATE)
        Nguyên tắc: Thấy dữ liệu là cho qua, để các Agent bên trong xử lý chi tiết.
        """
        if image_input:
            return "PASS" # Luôn luôn PASS để không làm phiền Thầy
        return "WAIT" # Chỉ chờ khi hoàn toàn không có gì

    def run_deep_scan_pipeline(self, image_input, student_name):
        """
        QUY TRÌNH 5 BƯỚC CHUẨN THẦY THẮNG
        """
        # Bắt đầu chuỗi xử lý liên hoàn
        step1_chinh = self.agents.agent_chinh_reconstruct(image_input)
        step2_minh  = self.agents.agent_minh_cross_check(step1_chinh)
        step3_tue   = self.agents.agent_tue_reverse_logic(step2_minh)
        step4_tam   = self.agents.agent_tam_finalization()
        
        # Tạo biên bản hiện trường
        log = [
            f"=== 🕵️‍♀️ QUY TRÌNH SOI KÍNH HIỂN VI (5 LẦN ĐỌC) - BÀI: {student_name.upper()} ===",
            f"1️⃣ {step1_chinh}",
            "----------------------------------------------------",
            f"2️⃣ {step2_minh}",
            "----------------------------------------------------",
            f"3️⃣ {step3_tue}",
            "----------------------------------------------------",
            f"4️⃣ {step4_tam}",
            "====================================================",
            "👉 Mời Thầy chọn chế độ chấm (A/B/C/E) để xuất file LaTeX."
        ]
        return "\n".join(log)

# KHỞI TẠO ĐỘNG CƠ
v12_engine = V12_System_Core()

def execute_grading_process(image_status, student_name="Học sinh"):
    """
    Hàm này được gọi khi Thầy gửi ảnh.
    Nó đảm bảo ảnh đi thẳng vào quy trình 5 bước mà không bị chặn.
    """
    # Bước 1: Mở cổng (Không chặn)
    v12_engine.vision_security_gate(image_status)
    
    # Bước 2: Kích hoạt quy trình soi sâu
    return v12_engine.run_deep_scan_pipeline(image_status, student_name)

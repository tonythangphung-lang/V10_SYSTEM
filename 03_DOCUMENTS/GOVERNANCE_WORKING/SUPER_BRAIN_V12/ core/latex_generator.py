class LaTeXGenerator:
    """
    NHIỆM VỤ: Xuất LaTeX ĐÚNG 100% file main.tex
    INPUT: Kết quả chấm tất cả học sinh
    OUTPUT: File .tex KHÔNG SAI 1 CHỮ
    """
    
    def __init__(self):
        # Load template MAIN.TEX
        with open("main.tex", "r", encoding="utf-8") as f:
            self.TEMPLATE = f.read()
    
    def generate(self, all_students: List[Dict]) -> str:
        """
        QUY TẮC VÀNG: GIỮ 100% CẤU TRÚC MAIN.TEX
        
        TRANG 1: BẢNG TỔNG HỢP
        ├─ Sắp xếp: Điểm cao → thấp
        ├─ Cột: TT, Họ tên, Điểm, Xếp loại, Ghi chú
        ├─ Màu: NavyBlue cho header
        └─ Font: Như mẫu (12pt, tabularx)
        
        TRANG 2: BẢNG THỐNG KÊ LỖI
        ├─ Cột: TT, Họ tên, Lỗi ĐK, Lỗi ĐV, Lỗi Logic, Mô tả
        ├─ Tích x vào ô lỗi
        └─ Ghi chú kí hiệu + Nguyên nhân/Giải pháp
        
        TRANG 3: ĐÁP ÁN MẪU (ADN)
        ├─ Đề bài (tái tạo)
        ├─ Lời giải mẫu 10 bước (từ ADN_Solver)
        ├─ Hình vẽ TikZ (nếu hình học)
        └─ Các bẫy thường gặp
        
        TRANG 4+: PHIẾU CHI TIẾT TỪNG HS
        ├─ Bảng 10-20 bước
        ├─ Cột: Bước, Nội dung, Chuẩn, Đạt, Ghi chú
        ├─ Tcolorbox phân tích lỗi (màu đỏ)
        ├─ Tcolorbox kết quả + nhận xét (màu xanh)
        └─ Phong cách: Gần gũi, nhẹ nhàng, khích lệ
        
        LỆNH QUAN TRỌNG (AI HAY SAI):
        └─ Header bảng:
            \color{white}\textbf{TT} & 
            \multicolumn{1}{c|}{\color{white}\textbf{Họ và Tên}} & ...
        """
        
        # Chuẩn bị dữ liệu
        latex_content = self.TEMPLATE
        
        # Thay placeholder TRANG 1
        table1 = self._generate_table1(all_students)
        latex_content = latex_content.replace("#PLACEHOLDER_STUDENT_TABLE#", table1)
        
        # Thay placeholder TRANG 2
        table2 = self._generate_table2(all_students)
        latex_content = latex_content.replace("#PLACEHOLDER_ERROR_TABLE#", table2)
        
        # Thay placeholder TRANG 3
        solution = self._generate_adn_solution(all_students[0]["adn_solution"])
        latex_content = latex_content.replace("#PLACEHOLDER_SOLUTION#", solution)
        
        # Thay placeholder TRANG 4+
        sheets = self._generate_student_sheets(all_students)
        latex_content = latex_content.replace("#PLACEHOLDER_SHEETS#", sheets)
        
        return latex_content

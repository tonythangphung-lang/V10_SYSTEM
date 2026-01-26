# ============================================
# MODULE 6: LATEX GENERATOR - XUẤT CHUẨN
# ============================================

class LaTeXGenerator:
    """
    MODULE 6 - TINH HOA 20, 21
    Xuất LaTeX chuẩn main.tex + Nhận xét sư phạm
    """
    
    def __init__(self, template_path: str = "knowledge/main.tex"):
        with open(template_path, "r", encoding="utf-8") as f:
            self.template = f.read()
        
        self.colors = {
            "header": "NavyBlue",
            "excellent": "ForestGreen",
            "good": "RoyalBlue",
            "average": "Goldenrod",
            "poor": "BrickRed",
            "error": "RedOrange",
            "bonus": "Emerald"
        }
    
    def generate(self, students_data: List[Dict], 
                adn_solution: Dict, 
                class_stats: Dict) -> str:
        """
        TẠO FILE LATEX ĐÚNG 100% CẤU TRÚC
        """
        
        # TRANG 1: Bảng tổng hợp
        table1 = self._generate_summary_table(students_data)
        
        # TRANG 2: Bảng thống kê lỗi
        table2 = self._generate_error_statistics(students_data)
        
        # TRANG 3: Đáp án mẫu ADN
        table3 = self._generate_adn_solution_page(adn_solution)
        
        # TRANG 4+: Phiếu chi tiết từng HS
        sheets = self._generate_student_sheets(students_data)
        
        # Thay thế placeholders
        latex = self.template
        latex = latex.replace("#PLACEHOLDER_STUDENT_TABLE#", table1)
        latex = latex.replace("#PLACEHOLDER_ERROR_TABLE#", table2)
        latex = latex.replace("#PLACEHOLDER_SOLUTION#", table3)
        latex = latex.replace("#PLACEHOLDER_SHEETS#", sheets)
        
        # Thêm thống kê lớp
        latex = self._add_class_statistics(latex, class_stats)
        
        return latex
    
    def _generate_summary_table(self, students_data: List[Dict]) -> str:
        """
        TRANG 1: BẢNG TỔNG HỢP
        Sắp xếp điểm cao → thấp
        """
        
        # Sắp xếp
        sorted_students = sorted(students_data, 
                                key=lambda x: x["score"]["total_score"], 
                                reverse=True)
        
        rows = []
        for i, student in enumerate(sorted_students, 1):
            score = student["score"]["total_score"]
            rank = student["score"]["rank"]
            
            # Màu theo xếp loại
            row_color = self._get_rank_color(rank)
            
            rows.append(f"""
            \\rowcolor{{{row_color}}}
            {i} & {student['name']} & {score:.2f} & {rank} & {student.get('teacher_note', '')} \\\\
            \\hline
            """)
        
        table = f"""
        \\begin{{tabularx}}{{\\textwidth}}{{ |c|X|c|c|c| }}
        \\hline
        \\rowcolor{{{self.colors['header']}}}
        \\color{{white}}\\textbf{{TT}} & 
        \\multicolumn{{1}}{{c|}}{{\\color{{white}}\\textbf{{Họ và Tên}}}} & 
        \\color{{white}}\\textbf{{Điểm}} & 
        \\color{{white}}\\textbf{{Xếp loại}} & 
        \\color{{white}}\\textbf{{Ghi chú}} \\\\
        \\hline
        {''.join(rows)}
        \\end{{tabularx}}
        """
        
        return table
    
    def _generate_error_statistics(self, students_data: List[Dict]) -> str:
        """
        TRANG 2: BẢNG THỐNG KÊ LỖI
        Tích x vào ô lỗi
        """
        
        # Tổng hợp lỗi
        error_counts = {}
        for student in students_data:
            for error in student.get("errors", []):
                if not error.get("is_propagated", False):
                    code = error["error_code"]
                    error_counts[code] = error_counts.get(code, 0) + 1
        
        # Tạo hàng
        rows = []
        error_codes = sorted(error_counts.keys())
        
        for code in error_codes:
            count = error_counts[code]
            percentage = (count / len(students_data)) * 100
            
            rows.append(f"""
            {code} & {self._get_error_description(code)} & {count} & {percentage:.1f}\\% & {self._get_solution_suggestion(code)} \\\\
            \\hline
            """)
        
        table = f"""
        \\begin{{tabularx}}{{\\textwidth}}{{ |c|X|c|c|X| }}
        \\hline
        \\rowcolor{{{self.colors['header']}}}
        \\color{{white}}\\textbf{{Mã lỗi}} & 
        \\color{{white}}\\textbf{{Mô tả}} & 
        \\color{{white}}\\textbf{{Số HS mắc}} & 
        \\color{{white}}\\textbf{{Tỉ lệ}} & 
        \\color{{white}}\\textbf{{Giải pháp}} \\\\
        \\hline
        {''.join(rows)}
        \\end{{tabularx}}
        """
        
        return table
    
    def _generate_adn_solution_page(self, adn_solution: Dict) -> str:
        """
        TRANG 3: ĐÁP ÁN MẪU ADN
        """
        
        steps_content = []
        for step in adn_solution.get("steps", []):
            steps_content.append(f"""
            \\textbf{{Bước {step['step_num']}:}} {step['content']}
            """)
        
        solution = f"""
        \\section*{{Đề bài}}
        {adn_solution.get('problem_text', '')}
        
        \\section*{{Lời giải mẫu (ADN Thầy Thắng)}}
        \\begin{{enumerate}}
        {' '.join(steps_content)}
        \\end{{enumerate}}
        
        \\section*{{Các bẫy thường gặp}}
        \\begin{{itemize}}
        \\item {adn_solution.get('common_traps', ['Không nêu điều kiện'])[0]}
        \\item {adn_solution.get('common_traps', ['Nhảy bước logic'])[1] if len(adn_solution.get('common_traps', [])) > 1 else 'Thiếu đơn vị'}
        \\item {adn_solution.get('common_traps', ['Sai công thức'])[2] if len(adn_solution.get('common_traps', [])) > 2 else 'Vẽ hình sai'}
        \\end{{itemize}}
        """
        
        return solution
    
    def _generate_student_sheets(self, students_data: List[Dict]) -> str:
        """
        TRANG 4+: PHIẾU CHI TIẾT TỪNG HS
        """
        
        sheets = []
        for student in students_data:
            sheet = self._generate_single_student_sheet(student)
            sheets.append(sheet)
            
        return "\n\\newpage\n".join(sheets)
    
    def _generate_single_student_sheet(self, student: Dict) -> str:
        """
        PHIẾU 1 HỌC SINH
        """
        
        # Header
        header = f"""
        \\begin{{tcolorbox}}[
            title={{{student['name']} - Điểm: {student['score']['total_score']:.2f}/10.0 - Xếp loại: {student['score']['rank']}}},
            colback=white,
            colframe={self._get_rank_color(student['score']['rank'])},
            fonttitle=\\bfseries,
            coltitle=black
        ]
        """
        
        # Bảng chi tiết từng bước
        steps_table = []
        for step in student.get("steps", []):
            step_num = step.get("step_num", 1)
            standard = step.get("standard_score", 0)
            achieved = step.get("achieved_score", 0)
            
            # Tìm lỗi trong bước này
            step_errors = [e for e in student.get("errors", []) 
                          if e.get("step_num") == step_num and not e.get("is_propagated", False)]
            
            error_notes = []
            for error in step_errors:
                error_notes.append(f"\\textcolor{{{self.colors['error']}}}{{\\textbf{{{error['error_code']}}}: {error['title']}}}")
            
            steps_table.append(f"""
            {step_num} & {step.get('content', '')[:50]}... & {standard:.2f} & {achieved:.2f} & {', '.join(error_notes) if error_notes else 'OK'} \\\\
            \\hline
            """)
        
        table = f"""
        \\begin{{tabularx}}{{\\textwidth}}{{ |c|X|c|c|X| }}
        \\hline
        \\rowcolor{{{self.colors['header']}}}
        \\color{{white}}\\textbf{{Bước}} & 
        \\color{{white}}\\textbf{{Nội dung}} & 
        \\color{{white}}\\textbf{{Chuẩn}} & 
        \\color{{white}}\\textbf{{Đạt}} & 
        \\color{{white}}\\textbf{{Ghi chú}} \\\\
        \\hline
        {''.join(steps_table)}
        \\end{{tabularx}}
        """
        
        # Nhận xét sư phạm (V10 Tâm)
        pedagogical_feedback = student.get("pedagogical_feedback", {})
        
        feedback_box = f"""
        \\begin{{tcolorbox}}[
            title={{Nhận xét của hệ thống}},
            colback=Emerald!10,
            colframe=Emerald
        ]
        \\textbf{{Điểm mạnh:}}
        \\begin{{itemize}}
        {''.join([f'\\\\item {s}' for s in pedagogical_feedback.get('strengths', ['Có cố gắng'])])}
        \\end{{itemize}}
        
        \\textbf{{Cần cải thiện:}}
        \\begin{{itemize}}
        {''.join([f'\\\\item {a}' for a in pedagogical_feedback.get('advice', ['Kiểm tra lại các bước giải'])])}
        \\end{{itemize}}
        
        \\textbf{{Lời khuyên:}} {pedagogical_feedback.get('encouragement', 'Tiếp tục phát huy!')}
        \\end{{tcolorbox}}
        """
        
        # Điểm thưởng (nếu có)
        bonuses = student.get("bonuses", [])
        if bonuses:
            bonus_box = f"""
            \\begin{{tcolorbox}}[
                title={{Điểm thưởng}},
                colback={self.colors['bonus']}!10,
                colframe={self.colors['bonus']}
            ]
            \\begin{{itemize}}
            {''.join([f'\\\\item {b.get("title", "")}: +{b.get("bonus", 0):.2f}đ' for b in bonuses])}
            \\end{{itemize}}
            \\end{{tcolorbox}}
            """
        else:
            bonus_box = ""
        
        # Kết hợp
        sheet = f"""
        {header}
        
        {table}
        
        \\vspace{{0.5cm}}
        
        {bonus_box}
        
        {feedback_box}
        \\end{{tcolorbox}}
        """
        
        return sheet
    
    def _add_class_statistics(self, latex: str, class_stats: Dict) -> str:
        """Thêm thống kê lớp vào cuối"""
        
        stats_text = f"""
        \\section*{{Thống kê lớp}}
        
        \\begin{{itemize}}
        \\item Sĩ số: {class_stats.get('total_students', 0)}
        \\item Điểm trung bình: {class_stats.get('average_score', 0):.2f}
        \\item Điểm cao nhất: {class_stats.get('max_score', 0):.2f}
        \\item Điểm thấp nhất: {class_stats.get('min_score', 0):.2f}
        \\item Tỉ lệ đạt: {class_stats.get('pass_rate', 0):.1f}\\% 
        \\item Lỗi phổ biến nhất: {class_stats.get('most_common_error', 'Không có')}
        \\end{{itemize}}
        """
        
        # Chèn trước \end{document}
        if "\\end{document}" in latex:
            latex = latex.replace("\\end{document}", stats_text + "\n\\end{document}")
            
        return latex
    
    # ========== TIỆN ÍCH ==========
    
    def _get_rank_color(self, rank: str) -> str:
        """Màu theo xếp loại"""
        color_map = {
            "XUẤT SẮC": self.colors["excellent"],
            "TỐT": self.colors["good"],
            "ĐẠT": self.colors["average"],
            "TẠM ỔN": "YellowOrange",
            "CHƯA ĐẠT": self.colors["poor"]
        }
        return color_map.get(rank, "gray")
    
    def _get_error_description(self, error_code: str) -> str:
        """Mô tả lỗi"""
        descriptions = {
            "P01": "Thiếu hình vẽ",
            "55": "Thiếu điều kiện",
            "L01": "Thiếu lập luận",
            "D39": "Thiếu đơn vị",
            "F51": "Sai logic cơ bản"
        }
        return descriptions.get(error_code, "Lỗi không xác định")
    
    def _get_solution_suggestion(self, error_code: str) -> str:
        """Gợi ý giải pháp"""
        suggestions = {
            "P01": "Luôn vẽ hình khi đề bài có yếu tố hình học",
            "55": "Kiểm tra ĐKXĐ trước khi giải phương trình",
            "L01": "Viết đầy đủ các bước biến đổi",
            "D39": "Nhớ ghi đơn vị cho kết quả cuối cùng",
            "F51": "Rà soát lại từng bước suy luận"
        }
        return suggestions.get(error_code, "Xem lại lý thuyết liên quan")

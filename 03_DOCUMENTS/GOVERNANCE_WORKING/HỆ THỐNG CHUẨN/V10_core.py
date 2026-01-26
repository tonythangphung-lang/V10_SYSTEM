# MODULE 1: ADN_SOLVER - TỰ GIẢI ĐỀ THEO ADN THẦY
class ADN_Solver:
    """
    NHIỆM VỤ: Tự giải đề bài theo ADN Thầy Thắng
    INPUT: Đề bài (text/image)
    OUTPUT: Lời giải mẫu 10 điểm
    """
    
    def __init__(self):
        # Load 4 ADN chuẩn
        self.adn_dai_so = ADN_DAI_SO_LOP_9_THI_VAO_10_V4
        self.adn_bat_dang_thuc = ADN_GIAI_BAT_DANG_THUC_V2
        self.adn_hinh_hoc = ADN_GIAI_HINH_HOC_THUAN_THCS_V3
        self.adn_tong_hop = ADN_GIAI_TOAN_PHONG_CACH_THAY_THANG_V1
        
    def solve(self, problem_text: str) -> Dict:
        """
        QUY TRÌNH GIẢI CHUẨN ADN:
        
        Bước 1: Nhận dạng bài toán
        ├─ Đại số / Hình học / BĐT?
        ├─ Lớp mấy? (6/7/8/9)
        └─ Mô hình nào? (hệ PT, tam giác, tỉ số...)
        
        Bước 2: Chọn ADN phù hợp
        ├─ Nếu đại số lớp 9 → ADN_DAI_SO
        ├─ Nếu BĐT → ADN_BAT_DANG_THUC
        ├─ Nếu hình học → ADN_HINH_HOC
        └─ Nếu tổng hợp → ADN_TONG_HOP
        
        Bước 3: Giải theo quy trình ADN
        ├─ Điều kiện xác định
        ├─ Chọn hướng chính (1 hướng duy nhất)
        ├─ Biến đổi tiết chế
        ├─ Kiểm nghiệm
        └─ Kết luận gọn
        
        Bước 4: Xuất lời giải mẫu
        └─ Format: 10 bước chuẩn, ngắn-rõ-thi cử
        """
        
        # 1. Nhận dạng
        problem_type = self._classify_problem(problem_text)
        
        # 2. Chọn ADN
        adn = self._select_adn(problem_type)
        
        # 3. Giải theo ADN
        solution_steps = adn.solve_step_by_step(problem_text)
        
        # 4. Xuất kết quả
        return {
            "problem_type": problem_type,
            "adn_used": adn.name,
            "solution_steps": solution_steps,  # List[Dict]: step_num, content, score
            "answer": solution_steps[-1]["result"],
            "total_steps": len(solution_steps)
        }
# MODULE 2: READER_5_PASSES - ĐỌC BÀI 5 LẦN
class Reader5Passes:
    """
    NHIỆM VỤ: Đọc bài học sinh 5 lần theo DANH_MUC_LOI_V2.8.1
    INPUT: Ảnh bài làm + OCR text
    OUTPUT: Phân tích đa chiều
    """
    
    def read_student_work(self, images: List, ocr_text: str) -> Dict:
        """
        LẦN 1: NHÌN TỔNG THỂ
        ├─ Số trang/ảnh
        ├─ Có hình vẽ không? (ZOOM_LOCK nếu mờ)
        ├─ Có điều kiện không?
        ├─ Có đơn vị không?
        ├─ Đáp số có trùng với lời giải mẫu không?
        └─ Gắn mã lỗi sơ bộ: P01, L01, 55...
        
        LẦN 2: ĐỌC NGƯỢC 1/3 CUỐI
        ├─ Từ kết luận → hiểu ý tưởng học sinh
        ├─ Loại bài gì? (hệ PT, tam giác, BĐT...)
        ├─ Đáp số đúng có đủ chứng minh không?
        └─ CẢNH BÁO: Không bị lừa bởi "đáp số đúng"
        
        LẦN 3: ĐỌC XUÔI TOÀN BỘ
        ├─ Kết nối 3 yếu tố: giả thiết - hình vẽ - lời giải
        ├─ Đặt câu hỏi ngược: ở đâu? tại sao? có trên hình không?
        ├─ Phát hiện: nhảy bước, thiếu lập luận, dùng sai công thức
        └─ KHÔNG TỰ BÙ cho học sinh
        
        LẦN 4: ĐỌC NGƯỢC TOÀN BỘ
        ├─ Từ cuối lên đầu
        ├─ Xây dựng sơ đồ tư duy học sinh
        ├─ Tìm vùng lõi, điểm mấu chốt
        └─ Soát lỗi từng dòng, từng chữ
        
        LẦN 5: PHÂN TÍCH TÂM LÝ
        ├─ Quan sát chữ viết (nét đẹp/xấu)
        ├─ Chỗ gạch xóa (sửa nhiều lần?)
        ├─ Hình dung bối cảnh làm bài
        ├─ Đối chiếu casebook_grading.pdf (tránh lặp lỗi AI cũ)
        └─ Thảo luận 4V10 (Chính-Minh-Tuệ-Tâm)
        """
        
        pass1_result = self._pass1_overview(images, ocr_text)
        pass2_result = self._pass2_reverse_third(ocr_text)
        pass3_result = self._pass3_forward_full(ocr_text)
        pass4_result = self._pass4_reverse_full(ocr_text)
        pass5_result = self._pass5_psychology(images, ocr_text)
        
        return {
            "pass1_overview": pass1_result,
            "pass2_reverse": pass2_result,
            "pass3_forward": pass3_result,
            "pass4_reverse": pass4_result,
            "pass5_psychology": pass5_result,
            "combined_insights": self._merge_insights(...)
        }

# MODULE 3: RECONSTRUCTOR - TÁI HIỆN TƯ DUY
class StudentThinkingReconstructor:
    """
    NHIỆM VỤ: Tái hiện tư duy học sinh + So sánh với ADN
    INPUT: Kết quả 5 lần đọc + Lời giải mẫu ADN
    OUTPUT: Sơ đồ tư duy + Chia 10-20 bước
    """
    
    def reconstruct(self, student_analysis: Dict, adn_solution: Dict) -> Dict:
        """
        BƯỚC 1: VẼ SƠ ĐỒ TƯ DUY HỌC SINH
        ├─ Input: Phân tích từ 5 lần đọc
        ├─ Output: Mind-map ngắn gọn
        └─ Tool: Reverse Reasoning (từ V10_ALL_IN_ONE)
        
        BƯỚC 2: CHIA NHỎ THÀNH 10-20 BƯỚC
        ├─ TH1: Hình học 1 câu → 20 bước
        ├─ TH2: Đại số (PT, hệ) → 10 bước
        ├─ TH3: Câu 1.5-5đ → chia theo 0.5đ
        ├─ TH4: Câu 1.0-1.5đ → chia theo 0.25đ
        ├─ TH5: Câu 0.5-1.0đ → chia theo 0.125đ
        └─ TH6: Bài nghi ngờ → 50 bước
        
        Nguyên tắc chia:
        ├─ Hình vẽ: 15% tổng điểm
        ├─ Nội dung: phân theo nhóm
        │   ├─ Nhóm điều kiện
        │   ├─ Nhóm đơn vị
        │   ├─ Nhóm kết luận
        │   ├─ Nhóm lập luận
        │   ├─ Nhóm công thức
        │   └─ Nhóm ý tưởng sáng tạo
        └─ Điểm các ý chia đều (nếu đề không quy định)
        
        BƯỚC 3: SO SÁNH VỚI ADN
        ├─ Học sinh đi đúng hướng ADN không?
        ├─ Bước nào khác? Tại sao khác?
        ├─ Có cách ngắn hơn không?
        └─ Điểm mạnh/yếu của bài học sinh
        """
        
        # Tạo mind-map
        student_mindmap = self.reverse_reasoner.build_mindmap(student_analysis)
        
        # Chia bước
        steps = self._divide_into_steps(student_analysis, adn_solution)
        
        # So sánh
        comparison = self._compare_with_adn(steps, adn_solution)
        
        return {
            "student_mindmap": student_mindmap,
            "steps": steps,  # List[Dict]: step_num, title, standard_score, content
            "comparison": comparison,
            "strengths": comparison["strengths"],
            "weaknesses": comparison["weaknesses"]
        }
# MODULE 4: ERROR_DETECTOR - ÁP MÃ LỖI + RED-TEAM
class ErrorDetector:
    """
    NHIỆM VỤ: Áp mã lỗi 60 mã + Red-Team kiểm tra chéo
    INPUT: Phân tích 20 bước
    OUTPUT: Danh sách lỗi + Chain of Evidence
    """
    
    def __init__(self):
        # Load 60 mã lỗi từ DANH_MUC_LOI_V2.8.1
        self.rubric_60 = self._load_rubric()
        
        # Khởi tạo 4V10
        self.v10_chinh = V10_Chinh()  # Quyết định chính
        self.v10_minh = V10_Minh()    # Audit lỗi
        self.v10_tue = V10_Tue()      # Đối soát barem
        self.v10_tam = V10_Tam()      # Nhận xét sư phạm
        
    def detect_errors(self, student_steps: List[Dict], adn_steps: List[Dict]) -> Dict:
        """
        BƯỚC 1: ÁP MÃ LỖI CHUYÊN SÂU (60 MÃ)
        ├─ Nhóm A: Số học & đại số (A01-A10) → trừ 0.25-0.5đ
        ├─ Nhóm B: Phương trình (B11-B20) → trừ 0.25đ
        ├─ Nhóm C: Biểu thức (C21-C30) → trừ 0.25đ
        ├─ Nhóm D: Hình học (D31-D40) → trừ 0.25đ
        ├─ Nhóm E: Thực tế (E41-E50) → trừ 0.25đ
        └─ Nhóm F: Tư duy (F51-F60) → trừ 0.25đ
        
        MÃ THƯỞNG:
        ├─ S01: Ý tưởng sáng tạo → +0.25đ
        ├─ S02: Vẽ đường phụ hợp lý → +0.25đ
        └─ S03: Trình bày sạch đẹp → +0.25đ
        
        NGUYÊN TẮC:
        ├─ Mỗi lỗi PHẢI có bằng chứng (where + quote)
        ├─ Không chắc → gắn ⚠ OCR-UNCERTAIN
        └─ OCR kém KHÔNG có quyền trừ logic
        
        BƯỚC 2: RED-TEAM KIỂM TRA CHÉO
        ├─ V10_Chính: "Tôi quyết định trừ L01 ở bước 5"
        ├─ V10_Minh: "Có bằng chứng không? Xem lại!"
        ├─ V10_Tuệ: "Đối soát barem: trừ 0.25đ/1.0đ = OK"
        └─ V10_Tâm: "Lời khuyên: Em cần lập luận rõ hơn"
        
        BƯỚC 3: CHAIN OF EVIDENCE
        ├─ Evidence_1: "Bước 5: Thiếu lập luận"
        │   ├─ Where: "Dòng 8-9"
        │   ├─ Quote: "... (x-10)(y+1.5) = xy [nhảy sang] 1.5x - 10y = 15"
        │   ├─ Expected: "Phải có dòng khai triển"
        │   ├─ Code: L01
        │   └─ Deduction: -0.25đ
        └─ Evidence_2: ...
        """
        
        # Bước 1: Duyệt từng bước học sinh
        errors = []
        for i, student_step in enumerate(student_steps):
            adn_step = adn_steps[i] if i < len(adn_steps) else None
            
            # So sánh
            step_errors = self._compare_step(student_step, adn_step)
            errors.extend(step_errors)
        
        # Bước 2: Red-Team
        errors = self._redteam_validate(errors)
        
        # Bước 3: Chain of Evidence
        evidence_chain = self._build_evidence_chain(errors)
        
        return {
            "errors": errors,
            "evidence_chain": evidence_chain,
            "v10_logs": self._get_4v10_logs(),
            "total_deduction": sum(e["deduction"] for e in errors)
        }
# MODULE 5: SCORER - TÍNH ĐIỂM CÔNG BẰNG
class FairScorer:
    """
    NHIỆM VỤ: Tính điểm chính xác + Xếp loại
    INPUT: Danh sách lỗi + Điểm chuẩn từng bước
    OUTPUT: Điểm cuối cùng + Xếp loại
    """
    
    def calculate_score(self, steps: List[Dict], errors: List[Dict], max_score: float = 10.0) -> Dict:
        """
        CÔNG THỨC TÍNH ĐIỂM:
        
        1. Điểm chuẩn từng bước (từ chia nhỏ 10-20 bước)
        2. Trừ điểm theo mã lỗi
        3. Cộng điểm thưởng (S01-S03)
        4. Áp luật đặc biệt:
           ├─ Conceptual Error → Điểm max chỉ còn 5/10
           ├─ Không có hình (P01) → Trừ 15% tổng điểm
           └─ Lỗi lan truyền (Propagated) → Không trừ
        
        NGUYÊN TẮC:
        ├─ Trừ đúng chỗ, không trừ lan
        ├─ Lỗi gốc (CONCEPTUAL) → trừ nặng
        ├─ Lỗi do bị ảnh hưởng (PROPAGATED) → trừ 0đ
        └─ Ưu tiên kết quả đúng (Luật L3)
        """
        
        # Tính điểm từng bước
        step_scores = []
        for step in steps:
            standard = step["standard_score"]
            achieved = standard  # Bắt đầu từ điểm tối đa
            
            # Trừ điểm theo lỗi trong bước này
            for error in errors:
                if error["step_num"] == step["step_num"]:
                    achieved -= error["deduction"]
            
            achieved = max(0, achieved)  # Không âm
            step_scores.append(achieved)
        
        # Tổng điểm
        total = sum(step_scores)
        
        # Cộng thưởng
        bonus = sum(e["bonus"] for e in errors if e.get("bonus", 0) > 0)
        total += bonus
        
        # Xếp loại
        rank = self._rank(total)
        
        return {
            "total_score": round(total, 2),
            "max_score": max_score,
            "step_scores": step_scores,
            "rank": rank,  # XUẤT SẮC, TỐT, ĐẠT, TẠM ỔN, CHƯA ĐẠT
            "bonus_applied": bonus
        }
    
    def _rank(self, score: float) -> str:
        """Xếp loại theo thang DANH_MUC_LOI"""
        if score >= 9.75:
            return "XUẤT SẮC"
        elif score >= 8.5:
            return "TỐT"
        elif score >= 7.75:
            return "ĐẠT"
        elif score >= 6.0:
            return "TẠM ỔN"
        else:
            return "CHƯA ĐẠT"

# MODULE 6: LATEX_GENERATOR - XUẤT CHUẨN MAIN.TEX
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

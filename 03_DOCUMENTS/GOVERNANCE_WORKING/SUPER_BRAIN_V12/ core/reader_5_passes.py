"""
MODULE 2: READER_5_PASSES - ĐỌC BÀI HỌC SINH 5 LẦN
Theo DANH_MUC_LOI_V2.8.1 - 7 LUẬT TỐI THƯỢNG
"""

import re
from typing import List, Dict, Any
from dataclasses import dataclass, field


@dataclass
class Pass1Result:
    """Kết quả lần đọc 1: Nhìn tổng thể"""
    num_pages: int
    has_figure: bool
    figure_location: str
    has_condition: bool
    has_unit: bool
    answer_matches: bool
    preliminary_errors: List[str]
    ocr_quality: str  # "GOOD" | "MEDIUM" | "POOR"


@dataclass
class Pass2Result:
    """Kết quả lần đọc 2: Đọc ngược 1/3 cuối"""
    conclusion: str
    student_intention: str
    problem_type_guess: str
    answer_correct: bool
    trap_detected: bool  # Đáp số đúng nhưng logic sai?


@dataclass
class Pass3Result:
    """Kết quả lần đọc 3: Đọc xuôi toàn bộ"""
    step_connections: List[Dict]  # Kết nối giả thiết - hình - lời giải
    missing_steps: List[int]
    wrong_formulas: List[Dict]
    self_补充_detected: bool  # AI tự bù logic?


@dataclass
class Pass4Result:
    """Kết quả lần đọc 4: Đọc ngược toàn bộ"""
    student_mindmap: Dict
    core_idea: str
    key_points: List[str]
    line_by_line_errors: List[Dict]


@dataclass
class Pass5Result:
    """Kết quả lần đọc 5: Phân tích tâm lý"""
    handwriting_quality: str  # "NEAT" | "MESSY" | "UNCLEAR"
    erasures_count: int
    psychological_state: str
    casebook_conflicts: List[str]  # Lỗi đã gặp trong casebook
    v10_discussion: Dict  # Thảo luận 4V10


class Reader5Passes:
    """
    ĐỌC BÀI HỌC SINH 5 LẦN - 7 LUẬT TỐI THƯỢNG
    
    LUẬT 1: LAW_IMAGE_GATE - Bắt buộc nhìn thấy ảnh
    LUẬT 2: LAW_HINH_CHECK + ZOOM_LOCK - Kiểm tra hình kỹ
    LUẬT 3: LAW_NO_OCR_PENALTY - OCR kém không trừ logic
    LUẬT 4: LAW_EVIDENCE_ONLY - Mọi lỗi phải có bằng chứng
    LUẬT 5: LAW_REVERSE_CHECK - Nhìn kết quả trước
    LUẬT 6: LAW_TEACHER_MARKS_SUPREME - Bút đỏ thầy là tối cao
    LUẬT 7: LAW_LATEX_FIDELITY - Xuất LaTeX giữ 100% format
    """
    
    def __init__(self):
        self.laws = self._load_supreme_laws()
        
    def _load_supreme_laws(self) -> Dict:
        """Load 7 luật tối thượng"""
        return {
            "L1_IMAGE_GATE": "Không có ảnh → trả về NO_IMAGE, KHÔNG chấm mô phỏng",
            "L2_HINH_CHECK": "Kiểm tra hình: vị trí, 2+ dấu hiệu thị giác, phóng to nếu mờ",
            "L3_NO_OCR_PENALTY": "OCR kém → gắn ⚠ OCR-UNCERTAIN, KHÔNG trừ điểm logic",
            "L4_EVIDENCE_ONLY": "Mỗi lỗi cần: where + quote. Không có → KHÔNG trừ",
            "L5_REVERSE_CHECK": "Kết quả đúng → chỉ trừ đúng bước thiếu, KHÔNG đổ domino",
            "L6_TEACHER_MARKS": "Bút đỏ thầy → bước đó 0 điểm (nếu thấy rõ)",
            "L7_LATEX_FIDELITY": "Giữ 100% format main.tex, KHÔNG tự sáng tạo"
        }
    
    def read_student_work(self, images: List[Any], ocr_text: str, 
                          teacher_marks: List[str] = None) -> Dict:
        """
        ĐỌC BÀI HỌC SINH QUA 5 LẦN
        
        Input:
        - images: Danh sách ảnh bài làm
        - ocr_text: Text từ OCR
        - teacher_marks: Ghi chú bút đỏ của thầy (nếu có)
        
        Output:
        - Combined insights từ 5 lần đọc
        """
        
        # LUẬT 1: Kiểm tra ảnh
        if not images or len(images) == 0:
            return {
                "status": "NO_IMAGE",
                "message": "LUẬT 1 VI PHẠM: Không có ảnh. Vui lòng gửi lại ảnh bài làm.",
                "image_status": "NO_IMAGE"
            }
        
        # LẦN 1: NHÌN TỔNG THỂ
        pass1 = self._pass1_overview(images, ocr_text)
        
        # LẦN 2: ĐỌC NGƯỢC 1/3 CUỐI
        pass2 = self._pass2_reverse_third(ocr_text)
        
        # LẦN 3: ĐỌC XUÔI TOÀN BỘ
        pass3 = self._pass3_forward_full(ocr_text, pass1.has_figure)
        
        # LẦN 4: ĐỌC NGƯỢC TOÀN BỘ
        pass4 = self._pass4_reverse_full(ocr_text, pass2)
        
        # LẦN 5: PHÂN TÍCH TÂM LÝ
        pass5 = self._pass5_psychology(images, ocr_text, teacher_marks)
        
        # TỔNG HỢP
        combined = self._merge_insights(pass1, pass2, pass3, pass4, pass5)
        
        return combined
    
    def _pass1_overview(self, images: List, ocr_text: str) -> Pass1Result:
        """
        LẦN 1: NHÌN TỔNG THỂ BÀI GIẢI
        
        Checklist:
        - Đếm số trang/ảnh
        - Có hình vẽ không? (LUẬT 2: ZOOM_LOCK nếu mờ)
        - Có điều kiện không? (ĐK, điều kiện, với...)
        - Có đơn vị không? (km, m, cm, giờ...)
        - Đáp số có trùng không?
        - Gắn mã lỗi sơ bộ
        """
        
        num_pages = len(images)
        
        # Kiểm tra hình vẽ (LUẬT 2)
        has_figure, figure_location = self._detect_figure(images, ocr_text)
        
        # Kiểm tra điều kiện
        has_condition = self._has_condition(ocr_text)
        
        # Kiểm tra đơn vị
        has_unit = self._has_unit(ocr_text)
        
        # Đánh giá OCR quality
        ocr_quality = self._assess_ocr_quality(ocr_text)
        
        # Mã lỗi sơ bộ
        prelim_errors = []
        if not has_figure and self._is_geometry_problem(ocr_text):
            prelim_errors.append("P01_SUSPECT: Có thể thiếu hình")
        if not has_condition and self._needs_condition(ocr_text):
            prelim_errors.append("F51: Thiếu điều kiện")
        if not has_unit and self._needs_unit(ocr_text):
            prelim_errors.append("55: Thiếu đơn vị")
        
        return Pass1Result(
            num_pages=num_pages,
            has_figure=has_figure,
            figure_location=figure_location,
            has_condition=has_condition,
            has_unit=has_unit,
            answer_matches=False,  # Chưa có ADN để so sánh
            preliminary_errors=prelim_errors,
            ocr_quality=ocr_quality
        )
    
    def _detect_figure(self, images: List, ocr_text: str) -> tuple:
        """
        LUẬT 2: HINH_CHECK + ZOOM_LOCK
        
        Quy trình:
        1. Xác định vị trí vùng hình (góc nào, trang nào)
        2. Mô tả ít nhất 2 dấu hiệu thị giác
        3. Nếu ảnh mờ → phóng to vùng góc
        4. Không chắc → gắn ⚠ OCR-UNCERTAIN, KHÔNG phạt P01
        """
        
        # Heuristic đơn giản: Tìm các từ khóa vẽ hình
        figure_keywords = [
            "hình vẽ", "vẽ hình", "đường thẳng", "điểm", "tam giác",
            "O", "A", "B", "C", "D", "M", "N"  # Tên điểm
        ]
        
        has_fig = any(k in ocr_text for k in figure_keywords)
        
        if has_fig:
            location = "Trang 1, góc trên (dự đoán từ OCR)"
        else:
            location = "KHÔNG PHÁT HIỆN"
        
        # TODO: Thực tế cần dùng CV để phát hiện hình vẽ trong ảnh
        
        return has_fig, location
    
    def _has_condition(self, text: str) -> bool:
        """Kiểm tra có điều kiện không"""
        condition_keywords = ["ĐK", "điều kiện", "với", "TMĐK", "TM ĐK", "đk:"]
        return any(k in text for k in condition_keywords)
    
    def _has_unit(self, text: str) -> bool:
        """Kiểm tra có đơn vị không"""
        units = ["km", "m", "cm", "mm", "kg", "g", "giờ", "phút", "giây", "°", "độ"]
        return any(u in text for u in units)
    
    def _is_geometry_problem(self, text: str) -> bool:
        """Có phải bài hình không"""
        geo_keywords = ["tam giác", "tứ giác", "đường tròn", "góc", "chứng minh"]
        return sum(k in text.lower() for k in geo_keywords) >= 2
    
    def _needs_condition(self, text: str) -> bool:
        """Bài này cần điều kiện không"""
        needs = ["gọi", "phương trình", "x", "y", "ẩn"]
        return any(n in text.lower() for n in needs)
    
    def _needs_unit(self, text: str) -> bool:
        """Bài này cần đơn vị không"""
        return any(k in text.lower() for k in ["quãng đường", "vận tốc", "thời gian", "diện tích", "độ dài"])
    
    def _assess_ocr_quality(self, text: str) -> str:
        """Đánh giá chất lượng OCR"""
        # Heuristic: Tính tỷ lệ ký tự lạ
        total_chars = len(text)
        if total_chars == 0:
            return "POOR"
        
        weird_chars = sum(1 for c in text if ord(c) > 127 and c not in "àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐ°×÷=≥≤√∫∑∏")
        
        weird_ratio = weird_chars / total_chars
        
        if weird_ratio < 0.05:
            return "GOOD"
        elif weird_ratio < 0.15:
            return "MEDIUM"
        else:
            return "POOR"
    
    def _pass2_reverse_third(self, ocr_text: str) -> Pass2Result:
        """
        LẦN 2: ĐỌC NGƯỢC 1/3 CUỐI
        
        Mục đích:
        - Hiểu ý tưởng học sinh từ kết luận
        - Nhận dạng dạng bài
        - CẢNH BÁO: Đáp số đúng ≠ lời giải đúng
        """
        
        lines = [l.strip() for l in ocr_text.split('\n') if l.strip()]
        third = len(lines) // 3
        last_third = lines[-third:] if third > 0 else lines
        
        # Tìm kết luận
        conclusion = ""
        for line in reversed(last_third):
            if any(k in line.lower() for k in ["kết luận", "vậy", "đáp số", "trả lời"]):
                conclusion = line
                break
        
        # Đoán ý tưởng học sinh
        intention = self._guess_student_intention(' '.join(last_third))
        
        # Đoán loại bài
        problem_type = self._guess_problem_type(' '.join(last_third))
        
        # Phát hiện bẫy
        trap = self._detect_trap(conclusion, last_third)
        
        return Pass2Result(
            conclusion=conclusion,
            student_intention=intention,
            problem_type_guess=problem_type,
            answer_correct=False,  # Chưa có ADN để so
            trap_detected=trap
        )
    
    def _guess_student_intention(self, text: str) -> str:
        """Đoán ý tưởng học sinh"""
        if "hệ phương trình" in text.lower():
            return "Học sinh dùng hệ PT để giải bài toán thực tế"
        elif "pythagore" in text.lower() or "pytago" in text.lower():
            return "Học sinh áp dụng định lý Pythagore"
        elif "đồng dạng" in text.lower():
            return "Học sinh dùng tam giác đồng dạng"
        else:
            return "Chưa rõ ý tưởng, cần đọc kỹ hơn"
    
    def _guess_problem_type(self, text: str) -> str:
        """Đoán loại bài từ 1/3 cuối"""
        if "km" in text and "giờ" in text:
            return "Bài toán vận tốc - quãng đường"
        elif "tam giác" in text.lower():
            return "Bài hình học tam giác"
        else:
            return "Chưa xác định"
    
    def _detect_trap(self, conclusion: str, last_lines: List[str]) -> bool:
        """
        Phát hiện bẫy: Đáp số đúng nhưng logic sai
        
        Dấu hiệu:
        - Kết luận có số
        - Nhưng thiếu lập luận ở các dòng trước
        """
        has_number = bool(re.search(r'\d+', conclusion))
        has_reasoning = any("vì" in l.lower() or "do" in l.lower() or "nên" in l.lower() 
                           for l in last_lines)
        
        return has_number and not has_reasoning
    
    def _pass3_forward_full(self, ocr_text: str, has_figure: bool) -> Pass3Result:
        """
        LẦN 3: ĐỌC XUÔI TOÀN BỘ
        
        Kết nối 3 yếu tố: Giả thiết - Hình vẽ - Lời giải
        KHÔNG TỰ BÙ cho học sinh
        """
        
        lines = [l.strip() for l in ocr_text.split('\n') if l.strip()]
        
        # Kết nối từng bước
        step_connections = []
        for i, line in enumerate(lines):
            connection = {
                "line": i+1,
                "text": line,
                "connects_to_figure": has_figure and self._mentions_figure_element(line),
                "connects_to_hypothesis": self._mentions_hypothesis(line),
                "has_reasoning": self._has_reasoning_word(line)
            }
            step_connections.append(connection)
        
        # Phát hiện nhảy bước (F53)
        missing_steps = self._find_missing_steps(lines)
        
        # Phát hiện công thức sai
        wrong_formulas = self._find_wrong_formulas(lines)
        
        # Phát hiện AI tự bù
        self_补充 = self._detect_self_补充(lines)
        
        return Pass3Result(
            step_connections=step_connections,
            missing_steps=missing_steps,
            wrong_formulas=wrong_formulas,
            self_补充_detected=self_补充
        )
    
    def _mentions_figure_element(self, line: str) -> bool:
        """Dòng này có nhắc đến điểm/đoạn trên hình không"""
        elements = re.findall(r'\b[A-Z]\b', line)  # Tìm chữ in hoa đơn (tên điểm)
        return len(elements) >= 2
    
    def _mentions_hypothesis(self, line: str) -> bool:
        """Có nhắc đến giả thiết không"""
        return any(k in line.lower() for k in ["cho", "giả thiết", "gt", "theo đề"])
    
    def _has_reasoning_word(self, line: str) -> bool:
        """Có từ lập luận không"""
        return any(k in line.lower() for k in ["vì", "do", "nên", "suy ra", "⇒", "=>", "→"])
    
    def _find_missing_steps(self, lines: List[str]) -> List[int]:
        """Tìm các bước bị nhảy (F53)"""
        missing = []
        
        for i in range(len(lines) - 1):
            curr = lines[i]
            next_line = lines[i+1]
            
            # Heuristic: Nếu dòng sau có "=" nhưng dòng trước không giải thích
            if "=" in next_line and not self._has_reasoning_word(curr):
                if not self._is_direct_calculation(curr, next_line):
                    missing.append(i+1)
        
        return missing
    
    def _is_direct_calculation(self, line1: str, line2: str) -> bool:
        """Có phải tính toán trực tiếp không"""
        # Đơn giản hóa: Nếu line1 cũng có dấu = thì OK
        return "=" in line1
    
    def _find_wrong_formulas(self, lines: List[str]) -> List[Dict]:
        """Tìm công thức sai"""
        wrong = []
        
        # Demo: Phát hiện một số lỗi phổ biến
        for i, line in enumerate(lines):
            # Lỗi: √(a+b) = √a + √b
            if re.search(r'√\([^)]+\+[^)]+\)\s*=\s*√[^+]+\s*\+\s*√', line):
                wrong.append({
                    "line": i+1,
                    "error": "C24: Tách căn sai",
                    "text": line
                })
        
        return wrong
    
    def _detect_self_补充(self, lines: List[str]) -> bool:
        """
        Phát hiện AI tự bù logic cho học sinh
        
        CẢNH BÁO: KHÔNG ĐƯỢC TỰ BÙ
        """
        # Heuristic: Nếu quá nhiều dòng có lập luận hoàn hảo → nghi ngờ
        reasoning_lines = sum(1 for line in lines if self._has_reasoning_word(line))
        ratio = reasoning_lines / len(lines) if lines else 0
        
        return ratio > 0.8  # > 80% dòng có lập luận → nghi ngờ AI tự bù
    
    def _pass4_reverse_full(self, ocr_text: str, pass2: Pass2Result) -> Pass4Result:
        """
        LẦN 4: ĐỌC NGƯỢC TOÀN BỘ
        
        Xây dựng sơ đồ tư duy học sinh
        Tìm vùng lõi
        """
        
        lines = [l.strip() for l in ocr_text.split('\n') if l.strip()]
        
        # Xây mindmap ngược từ cuối
        mindmap = self._build_reverse_mindmap(lines, pass2.conclusion)
        
        # Tìm ý tưởng cốt lõi
        core_idea = self._find_core_idea(mindmap)
        
        # Tìm điểm mấu chốt
        key_points = self._find_key_points(lines)
        
        # Soát lỗi từng dòng
        line_errors = self._check_line_by_line(lines)
        
        return Pass4Result(
            student_mindmap=mindmap,
            core_idea=core_idea,
            key_points=key_points,
            line_by_line_errors=line_errors
        )
    
    def _build_reverse_mindmap(self, lines: List[str], conclusion: str) -> Dict:
        """Xây mindmap từ kết luận ngược lên"""
        return {
            "conclusion": conclusion,
            "steps": [{"line": i+1, "content": line} for i, line in enumerate(lines)],
            "flow": "REVERSE"
        }
    
    def _find_core_idea(self, mindmap: Dict) -> str:
        """Tìm ý tưởng cốt lõi"""
        # Heuristic: Dòng có nhiều ký hiệu toán nhất
        steps = mindmap.get("steps", [])
        if not steps:
            return "Không xác định"
        
        max_math = max(steps, key=lambda s: s["content"].count("=") + s["content"].count("+"))
        return max_math["content"][:50] + "..."
    
    def _find_key_points(self, lines: List[str]) -> List[str]:
        """Tìm các điểm mấu chốt"""
        key_lines = []
        
        for line in lines:
            # Mấu chốt: Có công thức, có lập luận
            if "=" in line and any(k in line.lower() for k in ["vì", "do", "nên"]):
                key_lines.append(line[:60] + "...")
        
        return key_lines[:5]  # Top 5
    
    def _check_line_by_line(self, lines: List[str]) -> List[Dict]:
        """Soát lỗi từng dòng"""
        errors = []
        
        for i, line in enumerate(lines):
            # Demo: Kiểm tra thiếu đơn vị
            if re.search(r'=\s*\d+\s*$', line):  # Kết thúc bằng số
                errors.append({
                    "line": i+1,
                    "error": "55: Có thể thiếu đơn vị",
                    "text": line
                })
        
        return errors
    
    def _pass5_psychology(self, images: List, ocr_text: str, 
                         teacher_marks: List[str]) -> Pass5Result:
        """
        LẦN 5: PHÂN TÍCH TÂM LÝ
        
        - Quan sát chữ viết
        - Chỗ gạch xóa
        - Hình dung bối cảnh
        - Đối chiếu casebook
        - Thảo luận 4V10
        """
        
        # Đánh giá chữ viết
        handwriting = self._assess_handwriting(ocr_text)
        
        # Đếm gạch xóa (heuristic từ OCR)
        erasures = ocr_text.count("xxx") + ocr_text.count("//")
        
        # Tâm lý
        psych = self._infer_psychology(handwriting, erasures)
        
        # Đối chiếu casebook (TODO: Load từ file)
        casebook = ["Lỗi tự bù logic đã gặp ở HS001", "Lỗi thiếu TMĐK đã gặp ở HS012"]
        
        # Thảo luận 4V10
        v10_discussion = self._simulate_4v10_discussion(ocr_text)
        
        return Pass5Result(
            handwriting_quality=handwriting,
            erasures_count=erasures,
            psychological_state=psych,
            casebook_conflicts=casebook,
            v10_discussion=v10_discussion
        )
    
    def _assess_handwriting(self, text: str) -> str:
        """Đánh giá chữ viết (từ OCR quality)"""
        # Nếu OCR nhiều lỗi → chữ xấu
        errors = sum(1 for c in text if c in "���?")
        
        if errors < 5:
            return "NEAT"
        elif errors < 20:
            return "MESSY"
        else:
            return "UNCLEAR"
    
    def _infer_psychology(self, handwriting: str, erasures: int) -> str:
        """Suy luận tâm lý"""
        if handwriting == "NEAT" and erasures < 3:
            return "Tự tin, chuẩn bị kỹ"
        elif erasures > 10:
            return "Phân vân, sửa nhiều lần"
        else:
            return "Bình thường"
    
    def _simulate_4v10_discussion(self, text: str) -> Dict:
        """
        Mô phỏng thảo luận 4V10: Chính - Minh - Tuệ - Tâm
        
        Chính: Quyết định chấm
        Minh: Audit lỗi
        Tuệ: Đối soát barem
        Tâm: Nhận xét sư phạm
        """
        return {
            "CHINH": "Tôi thấy bài này OK, chỉ thiếu đơn vị",
            "MINH": "Đợi, xem lại bước 5, có lập luận không?",
            "TUE": "Điểm chuẩn bước 5 là 1.0đ, nếu thiếu lập luận trừ 0.25đ",
            "TAM": "Em nên viết đầy đủ 'Vì... nên...' để rõ ràng hơn"
        }
    
    def _merge_insights(self, p1, p2, p3, p4, p5) -> Dict:
        """Tổng hợp 5 lần đọc"""
        return {
            "pass1_overview": p1,
            "pass2_reverse": p2,
            "pass3_forward": p3,
            "pass4_reverse": p4,
            "pass5_psychology": p5,
            "combined_flags": {
                "has_figure": p1.has_figure,
                "has_condition": p1.has_condition,
                "has_unit": p1.has_unit,
                "trap_detected": p2.trap_detected,
                "self_补充_detected": p3.self_补充_detected,
                "ocr_quality": p1.ocr_quality
            },
            "priority_errors": p1.preliminary_errors + [e["error"] for e in p4.line_by_line_errors]
        }


# ============================================================================
# DEMO
# ============================================================================
if __name__ == "__main__":

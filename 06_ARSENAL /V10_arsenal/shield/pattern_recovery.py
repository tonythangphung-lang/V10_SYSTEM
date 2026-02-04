import re
from difflib import SequenceMatcher
from collections import defaultdict

class PatternRecoveryLayer:
    """
    Phục hồi cấu trúc và mẫu từ văn bản bị hỏng
    """
    
    def __init__(self):
        # Các mẫu toán học thường gặp
        self.math_patterns = {
            "angle": r"góc\s+[A-Z]{3}",
            "triangle": r"tam giác\s+[A-Z]{3}",
            "equation": r"[A-Za-z]+\s*=\s*.+",
            "proof_end": r"đpcm|⇒ đpcm|\(đpcm\)"
        }
        
        # Cấu trúc bài toán điển hình
        self.problem_structure = [
            "given", "prove", "solution", "conclusion"
        ]
        
        self.recovery_rules = self._load_recovery_rules()
    
    def recover_structure(self, text_lines: List[str], problem_type: str = "geometry") -> dict:
        """
        Phục hồi cấu trúc bài làm từ các dòng văn bản
        """
        recovered = {
            "sections": {},
            "corrected_lines": [],
            "confidence_scores": []
        }
        
        current_section = None
        section_buffer = []
        
        for i, line in enumerate(text_lines):
            # Xác định phần hiện tại dựa trên mẫu
            section = self._identify_section(line, problem_type)
            
            if section and section != current_section:
                # Lưu phần trước
                if current_section and section_buffer:
                    recovered["sections"][current_section] = self._clean_section(section_buffer)
                    section_buffer = []
                
                current_section = section
            
            # Khôi phục dòng bị hỏng
            corrected_line = self._recover_line(line, problem_type)
            section_buffer.append(corrected_line)
            
            # Tính điểm tin cậy
            confidence = self._calculate_line_confidence(corrected_line, line)
            recovered["confidence_scores"].append(confidence)
        
        # Lưu phần cuối
        if current_section and section_buffer:
            recovered["sections"][current_section] = self._clean_section(section_buffer)
        
        # Tái tạo toàn bộ văn bản đã sửa
        recovered["full_text"] = self._reconstruct_text(recovered["sections"])
        
        return recovered
    
    def _identify_section(self, line: str, problem_type: str) -> Optional[str]:
        """
        Nhận diện phần của bài toán (giả thiết, kết luận, chứng minh)
        """
        line_lower = line.lower().strip()
        
        # Kiểm tra các marker
        if any(marker in line_lower for marker in ["cho", "giả sử", "biết rằng"]):
            return "given"
        elif any(marker in line_lower for marker in ["chứng minh", "cm", "c/m"]):
            return "prove"
        elif any(marker in line_lower for marker in ["giải", "lời giải"]):
            return "solution"
        elif any(marker in line_lower for marker in ["kết luận", "vậy", "do đó"]):
            return "conclusion"
        
        return None
    
    def _recover_line(self, line: str, problem_type: str) -> str:
        """
        Khôi phục dòng văn bản bị hỏng
        """
        if not line.strip():
            return line
        
        recovered = line
        
        # Áp dụng các quy tắc sửa lỗi cụ thể
        for pattern, correction in self.recovery_rules.items():
            if re.search(pattern, line, re.IGNORECASE):
                recovered = re.sub(pattern, correction, recovered, flags=re.IGNORECASE)
        
        # Sửa lỗi ký tự toán học
        recovered = self._fix_math_symbols(recovered)
        
        # Sửa lỗi chính tả thường gặp
        recovered = self._fix_common_typos(recovered)
        
        # Đảm bảo định dạng công thức
        recovered = self._format_mathematical_expressions(recovered)
        
        return recovered
    
    def _fix_math_symbols(self, text: str) -> str:
        """Sửa lỗi ký tự toán học"""
        replacements = {
            r"goc": "góc",
            r"tam giac": "tam giác",
            r"vuong": "vuông",
            r"∥": "∥",  # song song
            r"⊥": "⊥",  # vuông góc
            r"≈": "≈",  # xấp xỉ
            r"∆": "△",  # tam giác
        }
        
        for wrong, correct in replacements.items():
            text = text.replace(wrong, correct)
        
        return text
    
    def _calculate_line_confidence(self, corrected: str, original: str) -> float:
        """
        Tính điểm tin cậy dựa trên độ tương đồng và hợp lệ
        """
        # Độ tương đồng với bản gốc
        similarity = SequenceMatcher(None, original, corrected).ratio()
        
        # Độ dài hợp lý
        length_score = 1.0 if 10 <= len(corrected) <= 200 else 0.5
        
        # Có chứa ký tự toán học hợp lệ
        math_score = 1.0 if self._contains_valid_math(corrected) else 0.7
        
        return (similarity * 0.4) + (length_score * 0.3) + (math_score * 0.3)

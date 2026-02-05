import re
from Levenshtein import distance as lev
from typing import List, Dict, Tuple

class ContextAwareCorrector:
    """
    CORE - Sửa lỗi OCR bằng trí thông minh ngữ cảnh
    """
    
    def __init__(self, context_engine: MathContextEngine):
        self.context_engine = context_engine
        self.confusing_pairs = {
            'O': ['0', 'D', 'Q'],
            '0': ['O', 'D'],
            'D': ['O', '0'],
            '2': ['Z', 'z'],
            'z': ['2', 'Z'],
            '6': ['b', 'G'],
            '1': ['l', 'I'],
            'l': ['1', 'I'],
            '5': ['S', 's'],
            'S': ['5', 's']
        }
        
        # Từ điển toán học
        self.math_vocab = self._load_math_vocabulary()
    
    def _load_math_vocabulary(self) -> Dict:
        """Tải từ vựng toán học"""
        return {
            "geometry_terms": {
                "góc": ["goc", "góc", "gôc", "góc"],
                "tam giác": ["tam giac", "tam giác", "tam giac", "tg"],
                "vuông": ["vuong", "vuông", "vương"],
                "song song": ["song song", "ss", "//"],
                "vuông góc": ["vuong goc", "vuông góc", "⊥"],
                "phân giác": ["phan giac", "phân giác", "pg"],
                "trung điểm": ["trung diem", "trung điểm", "td"],
                "đường tròn": ["duong tron", "đường tròn", "dt", "(O)"]
            },
            "common_abbreviations": {
                "cm": ["chung minh", "chứng minh", "c/m"],
                "đpcm": ["điều phải chứng minh", "dpcm"],
                "kl": ["kết luận"],
                "gt": ["giả thiết"]
            }
        }
    
    def correct_ocr_with_context(self, ocr_text: str, original_image_context: Dict = None) -> Dict:
        """
        Sửa lỗi OCR dựa trên ngữ cảnh toán học
        """
        # Bước 1: Phân tích ngữ cảnh từ OCR output
        context = self.context_engine.get_context_for_correction(ocr_text, ocr_text)
        
        # Bước 2: Chuẩn hóa cơ bản
        normalized = self._normalize_text(ocr_text)
        
        # Bước 3: Sửa lỗi ký tự dựa trên ngữ cảnh
        char_corrected = self._correct_characters_with_context(normalized, context)
        
        # Bước 4: Sửa lỗi từ/cụm từ
        phrase_corrected = self._correct_phrases_with_context(char_corrected, context)
        
        # Bước 5: Sửa lỗi logic hình học
        logic_corrected = self._correct_geometric_logic(phrase_corrected, context)
        
        # Bước 6: Xác thực và tính điểm tin cậy
        validation = self._validate_correction(logic_corrected, ocr_text, context)
        
        return {
            "original": ocr_text,
            "corrected": logic_corrected,
            "corrections_applied": validation["corrections"],
            "confidence_score": validation["confidence"],
            "context_used": context
        }
    
    def _normalize_text(self, text: str) -> str:
        """Chuẩn hóa văn bản cơ bản"""
        # Thay thế các ký tự đặc biệt
        replacements = {
            '\n': ' ',
            '\t': ' ',
            '  ': ' ',
            ' :': ':',
            ' ,': ',',
            ' .': '.'
        }
        
        for old, new in replacements.items():
            text = text.replace(old, new)
        
        return text.strip()
    
    def _correct_characters_with_context(self, text: str, context: Dict) -> str:
        """
        Sửa lỗi ký tự dựa trên ngữ cảnh
        """
        valid_points = set(context.get("valid_points", []))
        problem_type = context.get("problem_type", "")
        
        # Tìm các cụm 3 chữ cái (góc tiềm năng)
        angle_pattern = r'\b([A-Z0-9]{3})\b'
        matches = re.findall(angle_pattern, text)
        
        corrected_text = text
        
        for match in matches:
            # Kiểm tra xem có phải là góc không
            if self._looks_like_angle(match):
                # Kiểm tra các điểm hợp lệ
                corrected_angle = self._correct_angle_notation(match, valid_points, problem_type)
                if corrected_angle != match:
                    corrected_text = corrected_text.replace(match, corrected_angle)
        
        # Sửa lỗi ký tự đơn lẻ
        words = corrected_text.split()
        corrected_words = []
        
        for word in words:
            if len(word) == 1 and word.isupper():
                # Kiểm tra xem có phải là điểm hợp lệ không
                if word not in valid_points and valid_points:
                    # Tìm điểm hợp lệ gần nhất
                    best_match = self._find_best_point_match(word, valid_points)
                    if best_match:
                        corrected_words.append(best_match)
                        continue
            
            corrected_words.append(word)
        
        return ' '.join(corrected_words)
    
    def _correct_angle_notation(self, angle: str, valid_points: Set[str], problem_type: str) -> str:
        """Sửa ký hiệu góc dựa trên điểm hợp lệ"""
        if len(angle) != 3:
            return angle
        
        # Kiểm tra từng ký tự
        corrected_chars = []
        for i, char in enumerate(angle):
            if char not in valid_points:
                # Tìm ký tự hợp lệ gần nhất
                best_candidate = None
                best_score = 0
                
                for point in valid_points:
                    if point in self.confusing_pairs.get(char, []):
                        # Điểm nhầm lẫn trực tiếp
                        best_candidate = point
                        best_score = 0.9
                        break
                    
                    # Tính độ tương đồng
                    score = 1 - (lev(char, point) / max(len(char), len(point)))
                    if score > best_score:
                        best_score = score
                        best_candidate = point
                
                # Nếu tìm được ứng viên tốt
                if best_candidate and best_score > 0.5:
                    corrected_chars.append(best_candidate)
                else:
                    corrected_chars.append(char)
            else:
                corrected_chars.append(char)
        
        corrected = ''.join(corrected_chars)
        
        # Kiểm tra lại tính hợp lệ của góc
        if len(set(corrected)) != 3:
            # Nếu vẫn không hợp lệ, thử các tổ hợp khác
            if valid_points:
                possible_angles = []
                for p1 in valid_points:
                    for p2 in valid_points:
                        for p3 in valid_points:
                            if p1 != p2 and p2 != p3 and p1 != p3:
                                possible_angles.append(p1 + p2 + p3)
                
                if possible_angles:
                    # Tìm góc gần nhất
                    best_angle = min(possible_angles, 
                                   key=lambda x: lev(angle, x))
                    if lev(angle, best_angle) <= 1:  # Chỉ khác 1 ký tự
                        return best_angle
        
        return corrected
    
    def _correct_phrases_with_context(self, text: str, context: Dict) -> str:
        """Sửa lỗi cụm từ dựa trên ngữ cảnh"""
        corrected_text = text
        
        # Sửa từ vựng toán học
        for correct_term, variants in self.math_vocab["geometry_terms"].items():
            for variant in variants:
                if variant in corrected_text.lower():
                    # Thay thế bằng từ đúng
                    pattern = re.compile(re.escape(variant), re.IGNORECASE)
                    corrected_text = pattern.sub(correct_term, corrected_text)
        
        # Sửa viết tắt
        for abbreviation, expansions in self.math_vocab["common_abbreviations"].items():
            for expansion in expansions:
                if expansion in corrected_text.lower():
                    pattern = re.compile(re.escape(expansion), re.IGNORECASE)
                    corrected_text = pattern.sub(abbreviation, corrected_text)
        
        return corrected_text
    
    def _correct_geometric_logic(self, text: str, context: Dict) -> str:
        """Sửa lỗi logic hình học"""
        # Phát hiện mâu thuẫn logic
        contradictions = self._find_logical_contradictions(text, context)
        
        corrected_text = text
        
        for contradiction in contradictions:
            if contradiction["type"] == "invalid_angle":
                # Sửa góc không hợp lệ
                original = contradiction["original"]
                suggestion = contradiction["suggestion"]
                
                if suggestion:
                    corrected_text = corrected_text.replace(original, suggestion)
        
        return corrected_text
    
    def _find_logical_contradictions(self, text: str, context: Dict) -> List[Dict]:
        """Tìm mâu thuẫn logic trong văn bản"""
        contradictions = []
        
        # Tìm các góc được đề cập
        angles = re.findall(r'\b([A-Z]{3})\b', text)
        
        for angle in angles:
            # Kiểm tra tính hợp lệ
            if len(set(angle)) != 3:
                contradictions.append({
                    "type": "invalid_angle",
                    "original": angle,
                    "issue": "Góc có điểm trùng nhau",
                    "suggestion": self._suggest_valid_angle(angle, context)
                })
            
            # Kiểm tra xem điểm có hợp lệ không
            valid_points = set(context.get("valid_points", []))
            invalid_points = [p for p in angle if p not in valid_points]
            
            if invalid_points and valid_points:
                contradictions.append({
                    "type": "invalid_point_in_angle",
                    "original": angle,
                    "issue": f"Góc chứa điểm không hợp lệ: {invalid_points}",
                    "suggestion": self._suggest_valid_angle(angle, context)
                })
        
        return contradictions
    
    def _suggest_valid_angle(self, invalid_angle: str, context: Dict) -> str:
        """Đề xuất góc hợp lệ thay thế"""
        valid_points = context.get("valid_points", [])
        
        if not valid_points or len(invalid_angle) != 3:
            return None
        
        # Tạo các góc hợp lệ có thể
        possible_angles = []
        for p1 in valid_points:
            for p2 in valid_points:
                for p3 in valid_points:
                    if p1 != p2 and p2 != p3 and p1 != p3:
                        possible_angles.append(p1 + p2 + p3)
        
        if not possible_angles:
            return None
        
        # Tìm góc gần nhất
        best_angle = min(possible_angles, 
                       key=lambda x: lev(invalid_angle, x))
        
        # Chỉ đề xuất nếu đủ gần
        if lev(invalid_angle, best_angle) <= 1:
            return best_angle
        
        return None
    
    def _looks_like_angle(self, text: str) -> bool:
        """Kiểm tra xem có phải là ký hiệu góc không"""
        if len(text) != 3:
            return False
        
        # Góc thường là 3 chữ cái in hoa
        if not text.isalpha() or not text.isupper():
            return False
        
        # Không phải là từ có nghĩa
        common_words = ["AND", "BUT", "FOR", "THE", "YOU"]
        if text in common_words:
            return False
        
        return True
    
    def _find_best_point_match(self, char: str, valid_points: Set[str]) -> str:
        """Tìm điểm hợp lệ gần nhất với ký tự"""
        if not valid_points:
            return None
        
        best_match = None
        best_score = 0
        
        for point in valid_points:
            # Kiểm tra cặp nhầm lẫn
            if char in self.confusing_pairs and point in self.confusing_pairs[char]:
                return point
            
            # Tính độ tương đồng
            score = 1 - (lev(char, point) / max(len(char), len(point)))
            if score > best_score:
                best_score = score
                best_match = point
        
        # Chỉ trả về nếu đủ tự tin
        return best_match if best_score > 0.6 else None
    
    def _validate_correction(self, corrected: str, original: str, context: Dict) -> Dict:
        """Xác thực kết quả sửa lỗi"""
        # Tính độ tương đồng
        similarity = 1 - (lev(original, corrected) / max(len(original), len(corrected)))
        
        # Đếm số lần sửa
        corrections = []
        
        # So sánh từng từ
        orig_words = original.split()
        corr_words = corrected.split()
        
        for i in range(min(len(orig_words), len(corr_words))):
            if orig_words[i] != corr_words[i]:
                corrections.append({
                    "from": orig_words[i],
                    "to": corr_words[i],
                    "position": i
                })
        
        # Kiểm tra tính hợp lệ với ngữ cảnh
        context_validity = self._check_context_validity(corrected, context)
        
        # Tính điểm tin cậy tổng hợp
        confidence = (
            similarity * 0.3 +
            context_validity["validity_score"] * 0.4 +
            (1 - len(corrections) / max(len(orig_words), 1)) * 0.3
        )
        
        return {
            "similarity": similarity,
            "corrections": corrections,
            "total_corrections": len(corrections),
            "context_validity": context_validity,
            "confidence": confidence
        }
    
    def _check_context_validity(self, text: str, context: Dict) -> Dict:
        """Kiểm tra tính hợp lệ với ngữ cảnh"""
        valid_points = set(context.get("valid_points", []))
        
        # Trích xuất các điểm từ văn bản
        extracted_points = set(re.findall(r'\b([A-Z])\b', text))
        
        # Loại bỏ các điểm không hợp lệ
        invalid_points = extracted_points - valid_points
        
        # Tính điểm hợp lệ
        if not extracted_points:
            validity_score = 0.5
        else:
            validity_score = len(extracted_points - invalid_points) / len(extracted_points)
        
        return {
            "extracted_points": list(extracted_points),
            "invalid_points": list(invalid_points),
            "validity_score": validity_score,
            "is_valid": len(invalid_points) == 0
        }

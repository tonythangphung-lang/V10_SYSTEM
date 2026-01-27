# ============================================
# FILE 1: utils/ocr_normalizer.py
# ============================================

"""
OCR NORMALIZER - Chuẩn hóa OCR toán học Việt Nam
Tinh Hoa 11: OCR Normalizer (ký hiệu VN)
"""

import re
import json
from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class OCRCorrectionRule:
    pattern: str
    replacement: str
    context: str  # Toán học, hình học, đại số
    confidence: float = 0.95

class OCRNormalizer:
    """
    CHUẨN HÓA OCR CHO TOÁN HỌC VIỆT NAM
    
    ĐẶC BIỆT:
    - Xử lý chính xác ký hiệu toán học Việt Nam
    - 'Fe' → 'F ∈' (giữ ký hiệu thuộc)
    - 'AND' → 'Δ' (tam giác)
    - 'đồi đính' → 'đối đỉnh'
    """
    
    def __init__(self, config_path: str = "config/ocr_corrections.json"):
        # Từ điển lỗi OCR thường gặp trong toán học Việt Nam
        self.common_errors = {
            # KÝ HIỆU TOÁN HỌC
            'Fe': 'F ∈',          # Ký hiệu thuộc
            ' E ': ' ∈ ',         # Ký hiệu thuộc (cách)
            'e ': '∈ ',           # Ký hiệu thuộc (đầu dòng)
            ' thuoc ': ' ∈ ',     # Từ "thuộc" → ký hiệu
            ' giao ': ' ∩ ',      # Giao
            ' hop ': ' ∪ ',       # Hợp
            
            # HÌNH HỌC
            'AND': 'Δ',           # Tam giác
            'Tam giac': 'Δ',
            'tam giác': 'Δ',
            'goc': '∠',          # Góc
            'song song': '∥',    # Song song
            'vuong goc': '⊥',    # Vuông góc
            
            # THUẬT NGỮ TOÁN
            'đồi đính': 'đối đỉnh',
            'kẽ lời': 'kề bù',
            'so le': 'so le trong',
            'đồng vị': 'đồng vị',
            'tia doi': 'tia đối',
            'doan thang': 'đoạn thẳng',
            
            # VIẾT TẮT SAI
            'lày': 'lấy',
            'vày': 'vậy',
            'KLONG': 'KẾT LUẬN',
            'KL': 'KẾT LUẬN',
            'TM': 'Thỏa mãn',
            'tm': 'thỏa mãn',
            'o tm': 'không thỏa mãn',
            
            # CHỮ SỐ
            'O': '0',            # Chữ O → số 0
            'l': '1',            # Chữ l → số 1
            'I': '1',            # Chữ I → số 1
            'Z': '2',            # Chữ Z → số 2
            'S': '5',            # Chữ S → số 5
            
            # DẤU CÂU
            ' ,': ',',
            ' .': '.',
            ' ;': ';',
            ' :': ':',
            ' ?': '?',
            ' !': '!',
        }
        
        # Biểu thức chính quy phức tạp hơn
        self.regex_patterns = [
            (r'(\d+)\s*([×x])\s*(\d+)', r'\1 × \3'),        # Phép nhân
            (r'(\d+)\s*([÷:])\s*(\d+)', r'\1 ÷ \3'),        # Phép chia
            (r'sqrt\(([^)]+)\)', r'√(\1)'),                 # Căn bậc 2
            (r'pi\b', 'π'),                                 # Số pi
            (r'alpha\b', 'α'),                              # Alpha
            (r'beta\b', 'β'),                               # Beta
            (r'gamma\b', 'γ'),                              # Gamma
            (r'theta\b', 'θ'),                              # Theta
            (r'infinity\b', '∞'),                           # Vô cực
        ]
        
        # Từ khóa toán học để phát hiện ngữ cảnh
        self.math_keywords = [
            'chứng minh', 'giải', 'tính', 'tìm', 'vậy', 
            'suy ra', 'kết luận', 'ta có', 'do đó', 'mà',
            'vì', 'nên', 'điều kiện', 'phương trình', 'hệ phương trình',
            'tam giác', 'hình vuông', 'đường tròn', 'góc', 'đường thẳng'
        ]
        
        # Độ tin cậy OCR
        self.ocr_confidence_threshold = 0.8
        
    def normalize(self, text: str, image_quality: float = 0.9) -> Dict:
        """
        CHUẨN HÓA VĂN BẢN OCR
        
        Args:
            text: Văn bản đầu ra từ OCR
            image_quality: Chất lượng ảnh (0-1)
            
        Returns:
            Dict: {
                "normalized_text": str,
                "corrections_applied": List[Dict],
                "confidence": float,
                "has_math_symbols": bool,
                "ocr_uncertain": bool
            }
        """
        
        if not text:
            return {
                "normalized_text": "",
                "corrections_applied": [],
                "confidence": 0.0,
                "has_math_symbols": False,
                "ocr_uncertain": True
            }
        
        original_text = text
        corrections = []
        
        # BƯỚC 1: Sửa lỗi từ điển đơn giản
        for error, correction in self.common_errors.items():
            if error in text:
                text = text.replace(error, correction)
                corrections.append({
                    "from": error,
                    "to": correction,
                    "type": "dictionary_fix"
                })
        
        # BƯỚC 2: Sửa bằng regex patterns
        for pattern, replacement in self.regex_patterns:
            original = text
            text = re.sub(pattern, replacement, text)
            if original != text:
                corrections.append({
                    "from": pattern,
                    "to": replacement,
                    "type": "regex_fix"
                })
        
        # BƯỚC 3: Chuẩn hóa khoảng trắng
        text = self._normalize_whitespace(text)
        
        # BƯỚC 4: Phát hiện ký hiệu toán học
        has_math_symbols = self._detect_math_symbols(text)
        
        # BƯỚC 5: Ước tính độ tin cậy
        confidence = self._estimate_confidence(original_text, text, image_quality)
        
        # BƯỚC 6: Đánh dấu OCR uncertain nếu cần
        ocr_uncertain = confidence < self.ocr_confidence_threshold
        
        return {
            "normalized_text": text,
            "corrections_applied": corrections,
            "confidence": confidence,
            "has_math_symbols": has_math_symbols,
            "ocr_uncertain": ocr_uncertain,
            "original_length": len(original_text),
            "normalized_length": len(text)
        }
    
    def _normalize_whitespace(self, text: str) -> str:
        """Chuẩn hóa khoảng trắng - giữ khoảng trắng quanh ký hiệu toán"""
        
        # Danh sách ký hiệu cần khoảng trắng xung quanh
        symbols_with_spaces = ['=', '+', '-', '×', '÷', '∈', '∩', '∪', '∥', '⊥', '⇒', '→']
        
        # Danh sách ký hiệu KHÔNG cần khoảng trắng
        symbols_without_spaces = ['√', '∫', '∑', '∏', '∠', 'Δ']
        
        # Thêm khoảng trắng quanh ký hiệu
        for symbol in symbols_with_spaces:
            pattern = r'(\S)' + re.escape(symbol) + r'(\S)'
            replacement = r'\1 ' + symbol + r' \2'
            text = re.sub(pattern, replacement, text)
            
            pattern = r'(\S)' + re.escape(symbol)
            replacement = r'\1 ' + symbol
            text = re.sub(pattern, replacement, text)
            
            pattern = re.escape(symbol) + r'(\S)'
            replacement = symbol + r' \1'
            text = re.sub(pattern, replacement, text)
        
        # Xóa khoảng trắng thừa
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def _detect_math_symbols(self, text: str) -> bool:
        """Phát hiện văn bản có chứa ký hiệu toán học không"""
        
        math_symbols = ['=', '+', '-', '×', '÷', '√', '∫', '∑', '∏', '→', '∈', '⊂', '∠', '∥', '⊥', '∞', 'π', 'α', 'β', 'γ', 'θ']
        
        for symbol in math_symbols:
            if symbol in text:
                return True
        
        # Kiểm tra từ khóa toán học
        for keyword in self.math_keywords:
            if keyword in text.lower():
                return True
        
        # Kiểm tra số và biến
        math_patterns = [
            r'\d+',                    # Số
            r'[a-zA-Z]\s*=\s*\d+',    # Biến = số
            r'x\s*[+-]\s*\d+',        # x ± số
            r'y\s*=\s*[a-zA-Z]',      # y = biến
        ]
        
        for pattern in math_patterns:
            if re.search(pattern, text):
                return True
        
        return False
    
    def _estimate_confidence(self, original: str, normalized: str, image_quality: float) -> float:
        """Ước tính độ tin cậy của OCR"""
        
        confidence = 0.7  # Base confidence
        
        # Điều chỉnh theo chất lượng ảnh
        confidence *= image_quality
        
        # Điều chỉnh theo độ dài
        if len(original) > 10:
            confidence += 0.1
        elif len(original) < 3:
            confidence -= 0.2
        
        # Điều chỉnh theo số lần sửa
        changes = sum(1 for a, b in zip(original, normalized) if a != b)
        change_ratio = changes / max(len(original), 1)
        
        if change_ratio < 0.1:
            confidence += 0.1
        elif change_ratio > 0.3:
            confidence -= 0.2
        
        # Giới hạn trong [0, 1]
        return max(0.0, min(1.0, confidence))
    
    def process_page_9_example(self) -> Dict:
        """Xử lý ví dụ page_9.jpeg từ Trí Tâm V10"""
        
        ocr_error_text = """
        Lày Fe tia đổi của MA, MF=MA
        Xét A AND và AFME có:
        +) (\hat{MD} = \hat{FME}) (đồi đính)
        """
        
        result = self.normalize(ocr_error_text, image_quality=0.85)
        
        expected = """
        Lấy F ∈ tia đối của MA, MF=MA
        Xét Δ AMD và Δ FME có:
        +) (\hat{MD} = \hat{FME}) (đối đỉnh)
        """
        
        return {
            "input": ocr_error_text,
            "output": result["normalized_text"],
            "expected": expected.strip(),
            "matches_expected": result["normalized_text"].strip() == expected.strip(),
            "corrections": result["corrections_applied"]
        }

# File: gemini_brain.py

class GeminiUniversalBrain:
    """
    Hệ thống não bộ toàn diện cho Gemini
    """
    
    def __init__(self):
        self.universal_engine = UniversalContextEngine()
        self.analysis_cache = {}
        
    def process_with_full_context(self, ocr_text: str, image_path: str = None) -> Dict:
        """
        Xử lý với ngữ cảnh toàn diện
        """
        # Bước 1: Phân tích ngữ cảnh
        context_analysis = self.universal_engine.analyze_problem(ocr_text)
        
        # Bước 2: Tạo bộ sửa lỗi chuyên biệt
        corrector = self._create_specialized_corrector(context_analysis)
        
        # Bước 3: Sửa lỗi OCR dựa trên ngữ cảnh
        corrected_result = corrector.correct_ocr_with_context(ocr_text, context_analysis)
        
        # Bước 4: Đánh giá và gợi ý
        evaluation = self._evaluate_with_context(corrected_result, context_analysis)
        
        return {
            "original_ocr": ocr_text,
            "context_analysis": context_analysis,
            "corrected_text": corrected_result["corrected"],
            "correction_details": corrected_result.get("corrections_applied", []),
            "evaluation": evaluation,
            "suggested_next_steps": self._suggest_next_steps(context_analysis, evaluation)
        }
    
    def _create_specialized_corrector(self, context_analysis: Dict):
        """Tạo bộ sửa lỗi chuyên biệt dựa trên loại bài toán"""
        from context_aware_corrector import ContextAwareCorrector
        from math_context_engine import MathContextEngine
        
        # Sử dụng engine hình học làm base (có thể tùy chỉnh)
        base_engine = MathContextEngine()
        return ContextAwareCorrector(base_engine)
    
    def _evaluate_with_context(self, corrected_result: Dict, context_analysis: Dict) -> Dict:
        """Đánh giá kết quả dựa trên ngữ cảnh"""
        corrected_text = corrected_result["corrected"]
        
        # Đếm số lỗi đã sửa
        corrections = corrected_result.get("corrections_applied", [])
        
        # Kiểm tra tính hợp lệ với ngữ cảnh
        validity_score = self._calculate_context_validity(corrected_text, context_analysis)
        
        return {
            "corrections_count": len(corrections),
            "context_validity": validity_score,
            "overall_quality": self._assess_overall_quality(corrected_text, context_analysis),
            "potential_issues": self._find_potential_issues(corrected_text, context_analysis)
        }
    
    def _calculate_context_validity(self, text: str, context: Dict) -> float:
        """Tính điểm hợp lệ dựa trên ngữ cảnh"""
        category = context.get("problem_category", "")
        
        if category == "geometry":
            # Kiểm tra điểm và góc hợp lệ
            points = set(re.findall(r'\b([A-Z])\b', text))
            valid_points = set()
            if "entities" in context.get("specialized_analysis", {}):
                for entity in context["specialized_analysis"]["entities"]:
                    if entity.type == "point":
                        valid_points.add(entity.name)
            
            if valid_points:
                invalid_points = points - valid_points
                return 1.0 - (len(invalid_points) / len(points)) if points else 1.0
        
        return 1.0  # Mặc định
    
    def _suggest_next_steps(self, context_analysis: Dict, evaluation: Dict) -> List[str]:
        """Đề xuất bước tiếp theo"""
        suggestions = []
        
        # Dựa trên chất lượng OCR
        if evaluation.get("corrections_count", 0) > 5:
            suggestions.append("Cần kiểm tra lại chất lượng ảnh đầu vào")
        
        # Dựa trên ngữ cảnh
        category = context_analysis.get("problem_category", "")
        
        if category == "algebra":
            suggestions.append("Kiểm tra nghiệm bằng cách thay vào phương trình gốc")
        
        elif category == "combinatorics":
            suggestions.append("Thử với trường hợp nhỏ để xác minh kết quả")
        
        elif category == "geometry":
            suggestions.append("Vẽ hình để kiểm tra tính chính xác")
        
        return suggestions

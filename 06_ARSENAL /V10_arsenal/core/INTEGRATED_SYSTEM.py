import easyocr
import cv2
import numpy as np
from typing import Optional

class GeminiBrainSystem:
    """
    Hệ thống hoàn chỉnh: Não (ngữ cảnh) + Mắt (OCR)
    """
    
    def __init__(self, ocr_languages: List[str] = ['vi', 'en']):
        # Bộ não: Phân tích ngữ cảnh
        self.context_engine = MathContextEngine()
        
        # Bộ sửa lỗi
        self.corrector = ContextAwareCorrector(self.context_engine)
        
        # Đôi mắt: OCR engine
        self.ocr_reader = easyocr.Reader(ocr_languages)
        
        # Lịch sử xử lý
        self.processing_history = []
    
    def process_image_with_intelligence(self, image_path: str) -> Dict:
        """
        Xử lý ảnh với trí thông minh ngữ cảnh
        """
        # Bước 1: OCR cơ bản
        print("📖 Đang đọc văn bản từ ảnh...")
        ocr_result = self._basic_ocr(image_path)
        
        # Bước 2: Phân tích ngữ cảnh
        print("🧠 Đang phân tích ngữ cảnh toán học...")
        context_analysis = self.context_engine.analyze_problem_structure(ocr_result)
        
        # Bước 3: Sửa lỗi OCR dựa trên ngữ cảnh
        print("🔧 Đang sửa lỗi với trí thông minh ngữ cảnh...")
        correction_result = self.corrector.correct_ocr_with_context(
            ocr_result, 
            context_analysis
        )
        
        # Bước 4: Đánh giá kết quả
        print("📊 Đang đánh giá kết quả...")
        evaluation = self._evaluate_processing(
            ocr_result, 
            correction_result, 
            context_analysis
        )
        
        # Lưu vào lịch sử
        self.processing_history.append({
            "image_path": image_path,
            "timestamp": self._get_timestamp(),
            "result": correction_result,
            "evaluation": evaluation
        })
        
        return {
            "ocr_raw": ocr_result,
            "context_analysis": context_analysis,
            "correction_result": correction_result,
            "evaluation": evaluation,
            "final_text": correction_result["corrected"],
            "confidence": correction_result["confidence_score"]
        }
    
    def _basic_ocr(self, image_path: str) -> str:
        """OCR cơ bản với EasyOCR"""
        try:
            # Đọc ảnh
            result = self.ocr_reader.readtext(image_path, detail=0)
            return ' '.join(result)
        except Exception as e:
            print(f"❌ Lỗi OCR: {e}")
            return ""
    
    def _evaluate_processing(self, original: str, corrected: Dict, context: Dict) -> Dict:
        """Đánh giá quá trình xử lý"""
        # Tính cải thiện
        original_entities = len(self.context_engine._extract_entities(original))
        corrected_entities = len(self.context_engine._extract_entities(corrected["corrected"]))
        
        entity_improvement = corrected_entities - original_entities
        
        # Đánh giá chất lượng
        quality_metrics = {
            "ocr_quality": "good" if len(original) > 50 else "poor",
            "context_richness": "rich" if len(context["entities"]) > 5 else "moderate",
            "correction_impact": "high" if len(corrected["corrections_applied"]) > 3 else "low",
            "confidence_level": "high" if corrected["confidence_score"] > 0.8 else "medium",
            "entity_improvement": entity_improvement
        }
        
        # Đề xuất
        suggestions = []
        if quality_metrics["ocr_quality"] == "poor":
            suggestions.append("Chất lượng OCR thấp, xem xét cải thiện ảnh đầu vào")
        if quality_metrics["context_richness"] == "moderate":
            suggestions.append("Ngữ cảnh hạn chế, có thể gây khó khăn cho việc sửa lỗi")
        
        return {
            "quality_metrics": quality_metrics,
            "suggestions": suggestions,
            "processing_time": self._get_processing_time()
        }
    
    def _get_timestamp(self):
        from datetime import datetime
        return datetime.now().isoformat()
    
    def _get_processing_time(self):
        import time
        return time.time()
    
    def batch_process(self, image_paths: List[str]) -> List[Dict]:
        """Xử lý hàng loạt ảnh"""
        results = []
        
        for i, image_path in enumerate(image_paths):
            print(f"\n📁 Đang xử lý ảnh {i+1}/{len(image_paths)}: {image_path}")
            
            try:
                result = self.process_image_with_intelligence(image_path)
                results.append({
                    "image": image_path,
                    "success": True,
                    "result": result
                })
            except Exception as e:
                print(f"❌ Lỗi khi xử lý {image_path}: {e}")
                results.append({
                    "image": image_path,
                    "success": False,
                    "error": str(e)
                })
        
        return results
    
    def interactive_correction(self, ocr_text: str) -> Dict:
        """
        Chế độ tương tác: Người dùng có thể điều chỉnh
        """
        print("🤖 Chế độ tương tác sửa lỗi")
        print(f"Văn bản OCR gốc: {ocr_text}")
        
        # Phân tích tự động
        auto_result = self.corrector.correct_ocr_with_context(ocr_text)
        
        print(f"\n📝 Kết quả tự động:")
        print(f"Văn bản đã sửa: {auto_result['corrected']}")
        print(f"Độ tin cậy: {auto_result['confidence_score']:.2%}")
        
        # Hiển thị các sửa đổi
        if auto_result['corrections_applied']:
            print("\n🔍 Các sửa đổi đã áp dụng:")
            for correction in auto_result['corrections_applied']:
                print(f"  {correction['from']} → {correction['to']}")
        
        return auto_result

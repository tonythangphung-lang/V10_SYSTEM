import cv2
import numpy as np
from typing import List, Tuple, Optional
import logging

class ErrorToleranceShield:
    """
    Lớp bảo vệ chính, chịu đựng và xử lý ảnh chất lượng thấp
    """
    
    def __init__(self, tolerance_level: str = "high"):
        self.tolerance_config = {
            "low": {"blur_threshold": 100, "noise_threshold": 0.1, "retry_limit": 1},
            "medium": {"blur_threshold": 80, "noise_threshold": 0.15, "retry_limit": 2},
            "high": {"blur_threshold": 60, "noise_threshold": 0.2, "retry_limit": 3}
        }
        self.config = self.tolerance_config[tolerance_level]
        self.logger = logging.getLogger("Ironskin")
        
        # Các bộ lọc phục hồi
        self.recovery_filters = [
            self._apply_adaptive_threshold,
            self._apply_non_local_means,
            self._apply_sharpen_filter,
            self._apply_contrast_boost
        ]
    
    def assess_image_quality(self, image_path: str) -> dict:
        """
        Đánh giá chất lượng ảnh và đưa ra điểm số
        """
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        
        metrics = {
            "blur_score": self._calculate_blur_score(img),
            "noise_level": self._calculate_noise_level(img),
            "skew_angle": self._detect_skew_angle(img),
            "contrast_ratio": self._calculate_contrast(img),
            "brightness": np.mean(img)
        }
        
        # Xác định mức độ nghiêm trọng
        severity = "good"
        if metrics["blur_score"] < self.config["blur_threshold"]:
            severity = "blurry"
        if metrics["skew_angle"] > 10:
            severity = "skewed"
        if metrics["contrast_ratio"] < 20:
            severity = "low-contrast"
            
        metrics["severity"] = severity
        return metrics
    
    def apply_shield(self, image_path: str, ocr_text: str) -> Tuple[str, dict]:
        """
        Áp dụng khiên bảo vệ và trả về văn bản đã sửa lỗi
        """
        quality_report = self.assess_image_quality(image_path)
        
        if quality_report["severity"] != "good":
            self.logger.warning(f"Ảnh chất lượng thấp: {quality_report['severity']}")
            
            # Áp dụng các bộ lọc phục hồi
            recovered_text = self._recover_with_filters(image_path, ocr_text)
            
            # Ghi lại các lỗi đã sửa
            correction_log = {
                "original_quality": quality_report,
                "applied_filters": self._get_applied_filters(quality_report),
                "corrections_made": self._count_corrections(ocr_text, recovered_text)
            }
            
            return recovered_text, correction_log
        
        return ocr_text, {"status": "no_correction_needed"}
    
    def _recover_with_filters(self, image_path: str, text: str) -> str:
        """
        Áp dụng chuỗi bộ lọc phục hồi
        """
        img = cv2.imread(image_path)
        
        for i, filter_func in enumerate(self.recovery_filters):
            try:
                img = filter_func(img)
                self.logger.info(f"Áp dụng bộ lọc {i+1}: {filter_func.__name__}")
            except Exception as e:
                self.logger.error(f"Lỗi bộ lọc {i+1}: {e}")
        
        # Sau khi xử lý ảnh, chạy lại OCR
        # Giả sử có hàm run_ocr đã được định nghĩa
        recovered_text = self.run_ocr_on_processed_image(img)
        
        return recovered_text
    
    def _calculate_blur_score(self, img) -> float:
        """Tính điểm mờ bằng Laplacian variance"""
        return cv2.Laplacian(img, cv2.CV_64F).var()
    
    def _detect_skew_angle(self, img) -> float:
        """Phát hiện góc nghiêng bằng Hough Transform"""
        edges = cv2.Canny(img, 50, 150, apertureSize=3)
        lines = cv2.HoughLinesP(edges, 1, np.pi/180, 100, minLineLength=100, maxLineGap=10)
        
        if lines is not None:
            angles = []
            for line in lines:
                x1, y1, x2, y2 = line[0]
                angle = np.degrees(np.arctan2(y2 - y1, x2 - x1))
                angles.append(angle)
            
            if angles:
                return np.median(angles)
        
        return 0.0
    
    def _apply_adaptive_threshold(self, img):
        """Áp dụng ngưỡng thích ứng"""
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                    cv2.THRESH_BINARY, 11, 2)
    
    def _apply_non_local_means(self, img):
        """Khử nhiễu Non-local Means"""
        return cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)

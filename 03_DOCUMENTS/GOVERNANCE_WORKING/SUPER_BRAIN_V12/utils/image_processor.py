# ============================================
# FILE 3: utils/image_processor.py
# ============================================

"""
IMAGE PROCESSOR - Xử lý ảnh bài làm
Tiền xử lý ảnh để cải thiện chất lượng OCR
"""

import cv2
import numpy as np
from PIL import Image
import pytesseract
from typing import Dict, List, Tuple, Optional, Union
from dataclasses import dataclass
import os

@dataclass
class ImageProcessingResult:
    processed_image: np.ndarray
    processing_steps: List[Dict]
    quality_score: float
    recommended_ocr_language: str = "vie"

class ImageProcessor:
    """
    XỬ LÝ ẢNH BÀI LÀM HỌC SINH
    
    CHỨC NĂNG:
    - Pre-processing để cải thiện OCR
    - Phát hiện và chỉnh độ nghiêng
    - Cắt biên, xóa background
    - Tăng cường độ tương phản
    """
    
    def __init__(self, config_path: str = "config/image_processing.json"):
        self.config = self._load_config(config_path)
        
        # Các tham số xử lý ảnh
        self.default_params = {
            "resize_factor": 2.0,           # Tăng kích thước ảnh
            "blur_kernel": (3, 3),          # Kernel làm mờ
            "threshold_method": "adaptive", # Phương pháp threshold
            "adaptive_block_size": 11,      # Kích thước block adaptive
            "adaptive_c": 2,                # Hằng số adaptive
            "deskew_max_angle": 15,         # Góc nghiêng tối đa
            "contour_min_area": 100,        # Diện tích contour tối thiểu
            "quality_threshold": 0.7,       # Ngưỡng chất lượng
        }
    
    def _load_config(self, config_path: str) -> Dict:
        """Load cấu hình từ file"""
        default_config = {
            "preprocessing": {
                "enable_grayscale": True,
                "enable_binarization": True,
                "enable_deskew": True,
                "enable_denoise": True,
                "enable_contrast": True,
            },
            "ocr_settings": {
                "language": "vie",
                "config": "--psm 6 --oem 3",
                "char_whitelist": "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ=+-×÷√∫∑∏→∈⊂∠∥⊥∞πθαβγ",
            }
        }
        return default_config
    
    def process_for_ocr(self, image_path: str, output_path: str = None) -> ImageProcessingResult:
        """
        XỬ LÝ ẢNH ĐỂ TỐI ƯU OCR
        
        Args:
            image_path: Đường dẫn ảnh đầu vào
            output_path: Đường dẫn lưu ảnh đầu ra (optional)
            
        Returns:
            ImageProcessingResult
        """
        
        processing_steps = []
        
        try:
            # BƯỚC 1: Đọc ảnh
            print(f"📷 Đang đọc ảnh: {image_path}")
            original = cv2.imread(image_path)
            if original is None:
                raise FileNotFoundError(f"Không thể đọc ảnh: {image_path}")
            
            step1 = {"name": "read_image", "status": "success", "size": original.shape}
            processing_steps.append(step1)
            
            # BƯỚC 2: Tính chất lượng ảnh ban đầu
            original_quality = self._assess_image_quality(original)
            step2 = {"name": "assess_quality", "original_quality": original_quality}
            processing_steps.append(step2)
            
            current_image = original.copy()
            
            # BƯỚC 3: Resize ảnh nếu cần
            if original_quality < 0.6:
                current_image = self._resize_image(current_image, self.default_params["resize_factor"])
                step3 = {"name": "resize", "factor": self.default_params["resize_factor"]}
                processing_steps.append(step3)
            
            # BƯỚC 4: Chuyển sang grayscale
            if self.config["preprocessing"]["enable_grayscale"]:
                gray = cv2.cvtColor(current_image, cv2.COLOR_BGR2GRAY)
                current_image = gray
                step4 = {"name": "grayscale", "channels": 1}
                processing_steps.append(step4)
            
            # BƯỚC 5: Tăng cường độ tương phản
            if self.config["preprocessing"]["enable_contrast"]:
                current_image = self._enhance_contrast(current_image)
                step5 = {"name": "contrast_enhancement"}
                processing_steps.append(step5)
            
            # BƯỚC 6: Chỉnh độ nghiêng
            if self.config["preprocessing"]["enable_deskew"]:
                deskewed, deskew_angle = self._deskew_image(current_image)
                if deskew_angle != 0:
                    current_image = deskewed
                    step6 = {"name": "deskew", "angle": deskew_angle}
                    processing_steps.append(step6)
            
            # BƯỚC 7: Khử noise
            if self.config["preprocessing"]["enable_denoise"]:
                denoised = self._denoise_image(current_image)
                current_image = denoised
                step7 = {"name": "denoise"}
                processing_steps.append(step7)
            
            # BƯỚC 8: Binarization (chuyển đen trắng)
            if self.config["preprocessing"]["enable_binarization"]:
                binary = self._binarize_image(current_image)
                current_image = binary
                step8 = {"name": "binarization", "method": self.default_params["threshold_method"]}
                processing_steps.append(step8)
            
            # BƯỚC 9: Cắt biên thừa
            cropped = self._crop_borders(current_image)
            if cropped.shape != current_image.shape:
                current_image = cropped
                step9 = {"name": "crop_borders", "cropped_percentage": self._calculate_crop_percentage(original, cropped)}
                processing_steps.append(step9)
            
            # BƯỚC 10: Tính chất lượng sau xử lý
            final_quality = self._assess_image_quality(current_image)
            quality_improvement = final_quality - original_quality
            
            step10 = {
                "name": "final_assessment",
                "original_quality": original_quality,
                "final_quality": final_quality,
                "improvement": quality_improvement
            }
            processing_steps.append(step10)
            
            # Lưu ảnh đầu ra nếu có path
            if output_path:
                cv2.imwrite(output_path, current_image)
                step11 = {"name": "save_output", "path": output_path}
                processing_steps.append(step11)
            
            # Xác định ngôn ngữ OCR khuyến nghị
            recommended_lang = self._detect_language(current_image)
            
            return ImageProcessingResult(
                processed_image=current_image,
                processing_steps=processing_steps,
                quality_score=final_quality,
                recommended_ocr_language=recommended_lang
            )
            
        except Exception as e:
            print(f"❌ Lỗi xử lý ảnh: {str(e)}")
            
            error_step = {
                "name": "error",
                "error": str(e),
                "status": "failed"
            }
            processing_steps.append(error_step)
            
            # Trả về ảnh gốc nếu có lỗi
            return ImageProcessingResult(
                processed_image=original if 'original' in locals() else np.zeros((100, 100)),
                processing_steps=processing_steps,
                quality_score=0.0,
                recommended_ocr_language="vie"
            )
    
    def extract_text_with_ocr(self, image: np.ndarray, language: str = "vie") -> Dict:
        """
        TRÍCH XUẤT VĂN BẢN TỪ ẢNH DÙNG OCR
        
        Args:
            image: Ảnh đã xử lý
            language: Ngôn ngữ OCR
            
        Returns:
            Dict: Kết quả OCR
        """
        
        try:
            # Cấu hình Tesseract
            custom_config = self.config["ocr_settings"]["config"]
            
            # Thêm whitelist nếu có
            if "char_whitelist" in self.config["ocr_settings"]:
                whitelist = self.config["ocr_settings"]["char_whitelist"]
                custom_config += f" -c tessedit_char_whitelist={whitelist}"
            
            # Chạy OCR
            text = pytesseract.image_to_string(
                image, 
                lang=language,
                config=custom_config
            )
            
            # Lấy thông tin chi tiết
            data = pytesseract.image_to_data(
                image, 
                lang=language,
                config=custom_config,
                output_type=pytesseract.Output.DICT
            )
            
            # Tính độ tin cậy trung bình
            confidences = [float(conf) for conf in data['conf'] if conf != '-1']
            avg_confidence = np.mean(confidences) if confidences else 0.0
            
            # Phát hiện ký hiệu toán học
            has_math_symbols = self._detect_math_symbols_in_ocr(text)
            
            return {
                "text": text,
                "confidence": avg_confidence,
                "word_count": len(data['text']),
                "has_math_symbols": has_math_symbols,
                "raw_data": data
            }
            
        except Exception as e:
            return {
                "text": "",
                "confidence": 0.0,
                "error": str(e),
                "has_math_symbols": False
            }
    
    def process_multiple_images(self, image_paths: List[str], 
                              output_dir: str = "processed") -> Dict[str, ImageProcessingResult]:
        """
        XỬ LÝ NHIỀU ẢNH
        
        Args:
            image_paths: Danh sách đường dẫn ảnh
            output_dir: Thư mục lưu ảnh đã xử lý
            
        Returns:
            Dict: {image_path: result}
        """
        
        results = {}
        
        # Tạo thư mục output
        os.makedirs(output_dir, exist_ok=True)
        
        for i, image_path in enumerate(image_paths):
            print(f"\n🔄 Xử lý ảnh {i+1}/{len(image_paths)}: {os.path.basename(image_path)}")
            
            output_path = os.path.join(output_dir, f"processed_{i+1}.jpg")
            
            try:
                result = self.process_for_ocr(image_path, output_path)
                results[image_path] = result
                
                # OCR trên ảnh đã xử lý
                ocr_result = self.extract_text_with_ocr(
                    result.processed_image, 
                    result.recommended_ocr_language
                )
                
                result.ocr_result = ocr_result
                
                print(f"  ✅ Chất lượng: {result.quality_score:.2f}")
                print(f"  📝 OCR confidence: {ocr_result['confidence']:.1f}%")
                
            except Exception as e:
                print(f"  ❌ Lỗi: {str(e)}")
                results[image_path] = {"error": str(e)}
        
        return results
    
    # ========== CÁC PHƯƠNG THỨC XỬ LÝ ẢNH ==========
    
    def _resize_image(self, image: np.ndarray, factor: float) -> np.ndarray:
        """Thay đổi kích thước ảnh"""
        if factor == 1.0:
            return image
        
        height, width = image.shape[:2]
        new_width = int(width * factor)
        new_height = int(height * factor)
        
        return cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_CUBIC)
    
    def _enhance_contrast(self, image: np.ndarray) -> np.ndarray:
        """Tăng cường độ tương phản"""
        # CLAHE (Contrast Limited Adaptive Histogram Equalization)
        if len(image.shape) == 2:  # Grayscale
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            return clahe.apply(image)
        else:  # Color
            lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
            l, a, b = cv2.split(lab)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            l = clahe.apply(l)
            lab = cv2.merge([l, a, b])
            return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    
    def _deskew_image(self, image: np.ndarray) -> Tuple[np.ndarray, float]:
        """Phát hiện và chỉnh độ nghiêng"""
        
        # Tạo ảnh nhị phân để tìm contours
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Áp dụng threshold
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        
        # Tìm contours
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return image, 0.0
        
        # Tìm contour lớn nhất (giả sử là text block)
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Tính góc nghiêng từ bounding box
        rect = cv2.minAreaRect(largest_contour)
        angle = rect[-1]
        
        # Điều chỉnh góc
        if angle < -45:
            angle = 90 + angle
        elif angle > 45:
            angle = angle - 90
        
        # Chỉ xoay nếu góc đủ lớn
        if abs(angle) > 1.0 and abs(angle) <= self.default_params["deskew_max_angle"]:
            (h, w) = image.shape[:2]
            center = (w // 2, h // 2)
            M = cv2.getRotationMatrix2D(center, angle, 1.0)
            rotated = cv2.warpAffine(image, M, (w, h), 
                                   flags=cv2.INTER_CUBIC, 
                                   borderMode=cv2.BORDER_REPLICATE)
            return rotated, angle
        
        return image, 0.0
    
    def _denoise_image(self, image: np.ndarray) -> np.ndarray:
        """Khử noise"""
        if len(image.shape) == 3:  # Color
            return cv2.fastNlMeansDenoisingColored(image, None, 10, 10, 7, 21)
        else:  # Grayscale
            return cv2.fastNlMeansDenoising(image, None, 10, 7, 21)
    
    def _binarize_image(self, image: np.ndarray) -> np.ndarray:
        """Chuyển ảnh thành đen trắng"""
        
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        method = self.default_params["threshold_method"]
        
        if method == "adaptive":
            # Adaptive threshold
            binary = cv2.adaptiveThreshold(
                gray, 255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY,
                self.default_params["adaptive_block_size"],
                self.default_params["adaptive_c"]
            )
        elif method == "otsu":
            # Otsu's threshold
            _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        else:
            # Simple threshold
            _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        
        # Đảo ngược nếu chữ trắng trên nền đen
        white_pixels = np.sum(binary == 255)
        black_pixels = np.sum(binary == 0)
        
        if white_pixels > black_pixels:
            binary = cv2.bitwise_not(binary)
        
        return binary
    
    def _crop_borders(self, image: np.ndarray, margin: int = 20) -> np.ndarray:
        """Cắt bỏ biên thừa"""
        
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Tạo mask không phải background
        _, thresh = cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)
        
        # Tìm contours
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return image
        
        # Tìm bounding box của tất cả contours
        x_min, y_min = image.shape[1], image.shape[0]
        x_max, y_max = 0, 0
        
        for contour in contours:
            x, y, w, h = cv2.boundingRect(contour)
            x_min = min(x_min, x)
            y_min = min(y_min, y)
            x_max = max(x_max, x + w)
            y_max = max(y_max, y + h)
        
        # Thêm margin
        x_min = max(0, x_min - margin)
        y_min = max(0, y_min - margin)
        x_max = min(image.shape[1], x_max + margin)
        y_max = min(image.shape[0], y_max + margin)
        
        # Cắt ảnh
        cropped = image[y_min:y_max, x_min:x_max]
        
        return cropped
    
    def _assess_image_quality(self, image: np.ndarray) -> float:
        """Đánh giá chất lượng ảnh"""
        
        quality_score = 0.0
        
        # 1. Kiểm tra độ sắc nét (blur detection)
        blur_value = cv2.Laplacian(image, cv2.CV_64F).var()
        if blur_value > 100:
            quality_score += 0.3
        elif blur_value > 50:
            quality_score += 0.2
        else:
            quality_score += 0.1
        
        # 2. Kiểm tra độ tương phản
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        contrast = gray.std()
        if contrast > 50:
            quality_score += 0.3
        elif contrast > 30:
            quality_score += 0.2
        else:
            quality_score += 0.1
        
        # 3. Kiểm tra độ sáng
        brightness = gray.mean()
        if 100 <= brightness <= 200:
            quality_score += 0.2
        elif 50 <= brightness < 100 or 200 < brightness <= 220:
            quality_score += 0.15
        else:
            quality_score += 0.05
        
        # 4. Kiểm tra noise
        if len(image.shape) == 3:
            noise = cv2.fastNlMeansDenoisingColored(image, None, 10, 10, 7, 21)
        else:
            noise = cv2.fastNlMeansDenoising(image, None, 10, 7, 21)
        
        noise_level = np.abs(image.astype(float) - noise.astype(float)).mean()
        if noise_level < 10:
            quality_score += 0.2
        elif noise_level < 20:
            quality_score += 0.15
        else:
            quality_score += 0.1
        
        return min(1.0, quality_score)
    
    def _calculate_crop_percentage(self, original: np.ndarray, cropped: np.ndarray) -> float:
        """Tính phần trăm ảnh bị cắt"""
        original_area = original.shape[0] * original.shape[1]
        cropped_area = cropped.shape[0] * cropped.shape[1]
        
        if original_area == 0:
            return 0.0
        
        return (1.0 - (cropped_area / original_area)) * 100
    
    def _detect_language(self, image: np.ndarray) -> str:
        """Phát hiện ngôn ngữ từ ảnh"""
        # Hiện tại mặc định là tiếng Việt
        # Có thể mở rộng để phát hiện tiếng Anh/tiếng Việt
        
        # Simple heuristic: kiểm tra ký tự đặc biệt tiếng Việt
        ocr_result = self.extract_text_with_ocr(image, "vie")
        text = ocr_result["text"]
        
        vietnamese_chars = set('áàảãạăắằẳẵặâấầẩẫậéèẻẽẹêếềểễệíìỉĩịóòỏõọôốồổỗộơớờởỡợúùủũụưứừửữựýỳỷỹỵđ')
        
        count_vn = sum(1 for char in text if char in vietnamese_chars)
        
        if count_vn > 2:
            return "vie"
        else:
            return "eng"
    
    def _detect_math_symbols_in_ocr(self, text: str) -> bool:
        """Phát hiện ký hiệu toán học trong text OCR"""
        
        math_symbols = ['=', '+', '-', '×', '÷', '√', '∫', '∑', '∏', '→', '∈', '⊂', '∠', '∥', '⊥', '∞', 'π']
        
        for symbol in math_symbols:
            if symbol in text:
                return True
        
        # Kiểm tra pattern toán học
        math_patterns = [
            r'\d+\s*[+-×÷]\s*\d+',      # Số phép tính số
            r'[a-zA-Z]\s*=\s*\d+',      # Biến = số
            r'x\s*[+-]\s*\d+',          # x ± số
            r'y\s*=\s*[a-zA-Z]',        # y = biến
        ]
        
        for pattern in math_patterns:
            if re.search(pattern, text):
                return True
        
        return False
    
    def visualize_processing_steps(self, result: ImageProcessingResult, 
                                 save_path: str = None) -> np.ndarray:
        """Tạo visualization của các bước xử lý"""
        
        # Đơn giản: trả về ảnh đã xử lý
        # Có thể mở rộng để tạo grid nhiều ảnh
        return result.processed_image

# KMD_DEEP_V8_engine.py - ĐỘT PHÁ: GRID SWAPPING + STROKE AMPLIFICATION
import cv2
import numpy as np
import os
import json
import time
import math

# OCR setup
pytesseract = None
try:
    import pytesseract
except ImportError:
    print("⚠️  Install: pip install pytesseract")

# ==================== CORE BREAKTHROUGH ====================

def _detect_grid_orientation(gray):
    """Phát hiện hướng grid chính (ngang/dọc)"""
    # Sobel để tìm edges
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    
    # Tính độ mạnh của edges theo từng hướng
    strength_x = np.sum(np.abs(sobelx))
    strength_y = np.sum(np.abs(sobely))
    
    # Xác định hướng chính
    if strength_x > strength_y * 1.5:
        return "vertical"  # Grid dọc chiếm ưu thế
    elif strength_y > strength_x * 1.5:
        return "horizontal"  # Grid ngang chiếm ưu thế
    else:
        return "both"  # Cả hai

def _grid_swapping_technique(img_bgr):
    """
    KỸ THUẬT ĐỘT PHÁ: Thay thế grid bằng màu nền
    1. Xác định màu grid (xám nhạt)
    2. Xác định màu nền (trắng/cream)
    3. Thay pixel grid = màu nền
    4. Giữ nguyên pixel chữ
    """
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    
    # Phát hiện vùng grid (màu xám nhạt, saturation thấp)
    # Grid thường có Value cao và Saturation thấp
    lower_grid = np.array([0, 0, 180])  # Màu nhạt, gần trắng
    upper_grid = np.array([180, 50, 255])  # Saturation thấp (<50)
    grid_mask = cv2.inRange(hsv, lower_grid, upper_grid)
    
    # Phát hiện vùng nền (trắng hoàn toàn)
    lower_bg = np.array([0, 0, 240])
    upper_bg = np.array([180, 30, 255])
    bg_mask = cv2.inRange(hsv, lower_bg, upper_bg)
    
    # Tìm màu nền trung bình
    bg_pixels = img_bgr[bg_mask > 0]
    if len(bg_pixels) > 0:
        bg_color = np.median(bg_pixels, axis=0).astype(np.uint8)
    else:
        bg_color = np.array([255, 255, 255])  # Mặc định trắng
    
    # Tạo ảnh mới: thay grid bằng màu nền
    result = img_bgr.copy()
    result[grid_mask > 0] = bg_color
    
    # Làm mượt biên giới
    result = cv2.medianBlur(result, 3)
    
    return result, grid_mask

def _stroke_amplification(img_gray):
    """
    KHUẾCH ĐẠI NÉT CHỮ 200-300%
    1. Tìm edges của chữ (Canny)
    2. Dilation mạnh để làm dày nét
    3. Kết hợp với ảnh gốc
    """
    # Tăng độ tương phản trước
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    enhanced = clahe.apply(img_gray)
    
    # Phát hiện edges (chữ viết)
    edges = cv2.Canny(enhanced, 50, 150)
    
    # Làm dày edges (amplification)
    kernel = np.ones((3,3), np.uint8)
    thick_edges = cv2.dilate(edges, kernel, iterations=2)
    
    # Kết hợp edges dày vào ảnh gốc
    # Giảm giá trị pixel xung quanh edges để làm nổi chữ
    amplified = enhanced.copy().astype(np.float32)
    amplified[thick_edges > 0] = 0  # Chữ thành màu đen
    amplified = np.clip(amplified, 0, 255).astype(np.uint8)
    
    # Đảo ngược: chữ trắng trên nền đen cho OCR
    amplified = 255 - amplified
    
    return amplified

def _frequency_selective_grid_removal(gray):
    """
    Loại bỏ selectiv các tần số grid
    Sử dụng FFT + notch filter tại các tần số grid
    """
    # FFT
    dft = cv2.dft(np.float32(gray), flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    
    rows, cols = gray.shape
    crow, ccol = rows//2, cols//2
    
    # Tạo mask notch filter
    mask = np.ones((rows, cols, 2), np.uint8)
    
    # Xác định tần số grid (dựa trên khoảng cách grid)
    grid_freq = min(rows, cols) // 25  # Giả định 25 pixel/ô
    
    # Tạo các notch tại tần số grid và harmonics
    for r in range(rows):
        for c in range(cols):
            dist = np.sqrt((r-crow)**2 + (c-ccol)**2)
            # Che các tần số gần grid_freq và bội số
            for k in range(1, 4):
                if abs(dist - k*grid_freq) < 5:
                    mask[r, c] = 0
                    break
    
    # Áp dụng mask
    fshift = dft_shift * mask
    f_ishift = np.fft.ifftshift(fshift)
    img_back = cv2.idft(f_ishift)
    img_back = cv2.magnitude(img_back[:,:,0], img_back[:,:,1])
    
    # Chuẩn hóa
    img_back = np.clip(img_back, 0, 255).astype(np.uint8)
    
    return img_back

def _math_optimized_binarization(gray):
    """
    Binarization tối ưu cho toán học:
    - Adaptive threshold với window nhỏ
    - Kết hợp Otsu cho toàn ảnh
    - Post-processing giữ cấu trúc chữ
    """
    # Method 1: Adaptive Gaussian
    adaptive = cv2.adaptiveThreshold(gray, 255, 
                                     cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY_INV, 21, 7)
    
    # Method 2: Otsu global
    _, otsu = cv2.threshold(gray, 0, 255, 
                            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    
    # Method 3: Sauvola local (implement đơn giản)
    window_size = 31
    k = 0.2
    mean = cv2.blur(gray.astype(np.float32), (window_size, window_size))
    mean_sq = cv2.blur(gray.astype(np.float32)**2, (window_size, window_size))
    std = np.sqrt(np.maximum(mean_sq - mean**2, 0))
    threshold = mean * (1 + k * (std / 128 - 1))
    sauvola = (gray > threshold).astype(np.uint8) * 255
    
    # Kết hợp: lấy intersection của adaptive và otsu
    combined = cv2.bitwise_and(adaptive, otsu)
    
    # Thêm phần của sauvola nếu cần
    combined = cv2.bitwise_or(combined, sauvola)
    
    # Làm sạch: đóng các lỗ nhỏ trong chữ
    kernel = np.ones((2,2), np.uint8)
    cleaned = cv2.morphologyEx(combined, cv2.MORPH_CLOSE, kernel)
    
    # Xóa các blob quá nhỏ (noise)
    cleaned = cv2.medianBlur(cleaned, 3)
    
    return cleaned

# ==================== OCR OPTIMIZED FOR MATH ====================

def _ocr_for_handwritten_math(img_bin):
    """OCR tối ưu cho chữ viết tay toán học"""
    if pytesseract is None:
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}
    
    # Config CHUYÊN BIỆT cho toán học
    configs = [
        # Config 1: Cho công thức toán
        ('--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789+-xX*/:()=.,[]{}<> ', "math"),
        # Config 2: Cho chữ viết tay
        ('--oem 3 --psm 11 -c tessedit_char_whitelist=0123456789+-xX*/:()=.,[]{}<> ', "handwritten"),
        # Config 3: Dòng đơn
        ('--oem 3 --psm 7 -c tessedit_char_whitelist=0123456789+-xX*/:()=.,[]{}<> ', "single_line"),
    ]
    
    best_result = None
    best_score = -1
    
    for config, config_name in configs:
        try:
            # Tesseract cần chữ đen trên nền trắng
            img_for_ocr = cv2.bitwise_not(img_bin)
            
            data = pytesseract.image_to_data(
                img_for_ocr,
                config=config,
                output_type=pytesseract.Output.DICT,
                lang='eng'
            )
            
            # Tính confidence
            valid_confs = [float(c)/100 for c in data['conf'] if int(c) > 0]
            if not valid_confs:
                continue
                
            avg_conf = np.mean(valid_confs)
            
            # Lấy text
            words = []
            for i, word in enumerate(data['text']):
                if int(data['conf'][i]) > 0 and word.strip():
                    words.append(word.strip())
            
            text = ' '.join(words)
            
            # Đếm thành phần toán học
            digits = sum(c.isdigit() for c in text)
            ops = sum(c in '+-xX*/:' for c in text)
            eq = text.count('=')
            
            # Tính score (ưu tiên conf và có đủ digits+ops)
            score = avg_conf * 0.6
            if digits >= 5:
                score += 0.2
            if ops >= 3:
                score += 0.1
            if eq >= 1:
                score += 0.1
            
            result = {
                "conf": float(avg_conf),
                "text": text[:500],  # Giới hạn độ dài
                "digits": digits,
                "ops": ops,
                "eq": eq,
                "score": float(score),
                "config": config_name
            }
            
            if score > best_score:
                best_score = score
                best_result = result
                
        except Exception as e:
            print(f"⚠️  OCR config {config_name} error: {e}")
            continue
    
    if best_result is None:
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}
    
    return best_result

# ==================== MAIN PROCESSOR V8 ====================

def process_image_v8(image_path, output_dir, debug=True):
    """Xử lý ảnh với công nghệ đột phá V8"""
    start_time = time.time()
    
    # Đọc ảnh
    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        return {"error": "Cannot read image", "decision": "RECAPTURE"}
    
    # Chuẩn bị thư mục debug
    debug_dir = os.path.join(output_dir, "debug_v8")
    os.makedirs(debug_dir, exist_ok=True)
    
    # Lưu ảnh gốc để debug
    if debug:
        cv2.imwrite(os.path.join(debug_dir, "0_original.jpg"), img_bgr)
    
    # ========== BƯỚC 1: GRID SWAPPING ==========
    swapped, grid_mask = _grid_swapping_technique(img_bgr)
    swapped_gray = cv2.cvtColor(swapped, cv2.COLOR_BGR2GRAY)
    
    if debug:
        cv2.imwrite(os.path.join(debug_dir, "1_grid_swapped.jpg"), swapped)
        cv2.imwrite(os.path.join(debug_dir, "1_grid_mask.jpg"), grid_mask)
    
    # ========== BƯỚC 2: FREQUENCY SELECTIVE REMOVAL ==========
    freq_cleaned = _frequency_selective_grid_removal(swapped_gray)
    
    if debug:
        cv2.imwrite(os.path.join(debug_dir, "2_freq_cleaned.jpg"), freq_cleaned)
    
    # ========== BƯỚC 3: STROKE AMPLIFICATION ==========
    amplified = _stroke_amplification(freq_cleaned)
    
    if debug:
        cv2.imwrite(os.path.join(debug_dir, "3_stroke_amplified.jpg"), amplified)
    
    # ========== BƯỚC 4: MATH-OPTIMIZED BINARIZATION ==========
    binary = _math_optimized_binarization(amplified)
    
    if debug:
        cv2.imwrite(os.path.join(debug_dir, "4_binary.jpg"), binary)
    
    # ========== BƯỚC 5: OCR CHUYÊN BIỆT ==========
    ocr_result = _ocr_for_handwritten_math(binary)
    
    # ========== QUYẾT ĐỊNH ==========
    if (ocr_result["conf"] >= 0.20 and 
        ocr_result["digits"] >= 8 and 
        ocr_result["ops"] >= 3):
        decision = "PASS_HARD"
    elif (ocr_result["conf"] >= 0.12 and 
          ocr_result["digits"] >= 8 and 
          ocr_result["ops"] >= 3):
        decision = "PASS_SOFT"
    else:
        # Kiểm tra nếu grid quá dày
        grid_percentage = np.sum(grid_mask > 0) / (grid_mask.shape[0] * grid_mask.shape[1])
        if grid_percentage > 0.25:  # Grid chiếm >25%
            decision = "OLY_DENSE_ROUTE_4V10"
        else:
            decision = "RECAPTURE"
    
    # ========== KẾT QUẢ ==========
    result = {
        "image_name": os.path.basename(image_path),
        "processing_time": time.time() - start_time,
        "grid_percentage": float(grid_percentage),
        "ocr_config": ocr_result.get("config", "unknown"),
        "ocr_conf": ocr_result["conf"],
        "digits": ocr_result["digits"],
        "ops": ocr_result["ops"],
        "eq": ocr_result["eq"],
        "math_score": ocr_result["score"],
        "text_preview": ocr_result["text"][:100],
        "decision": decision,
        "debug_images": {
            "grid_swapped": "1_grid_swapped.jpg",
            "freq_cleaned": "2_freq_cleaned.jpg",
            "stroke_amplified": "3_stroke_amplified.jpg",
            "binary": "4_binary.jpg"
        } if debug else {}
    }
    
    return result

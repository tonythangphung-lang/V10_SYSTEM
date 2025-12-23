# KMD_DEEP_V7_engine.py - CÔNG CỤ ĐỘT PHÁ "GRID ANNIHILATOR"
import cv2
import numpy as np
import os
import json
import time
import random
import math
from typing import Any, Dict, List, Tuple, Optional

# ========================= OCR SETUP =========================
pytesseract = None
try:
    import pytesseract
except ImportError:
    print("⚠️  pytesseract not installed. OCR will return 0.0 confidence.")

# ========================= PHÁ VỠ GRID BẰNG 3 KỸ THUẬT MỚI =========================

def _adaptive_grid_killer_v2(gray: np.ndarray) -> np.ndarray:
    """Phá grid dày bằng morphological reconstruction"""
    # Tìm các đường grid dọc và ngang
    kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (gray.shape[1]//30, 1))
    kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, gray.shape[0]//30))
    
    # Mở morphology để tách grid
    hor = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel_h)
    ver = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel_v)
    grid = cv2.bitwise_or(hor, ver)
    
    # Tạo mask bảo vệ chữ viết
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 21, 7)
    protect = cv2.dilate(thresh, np.ones((3,3), np.uint8), iterations=1)
    
    # Xóa grid nhưng bảo vệ chữ
    grid_only = cv2.bitwise_and(grid, cv2.bitwise_not(protect))
    cleaned = cv2.inpaint(gray, grid_only, 3, cv2.INPAINT_TELEA)
    
    return cleaned

def _color_separation_extreme(img_bgr: np.ndarray) -> np.ndarray:
    """Tách màu cực đoan: grid thường có màu xám nhạt"""
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)
    
    # Grid thường ở kênh L với giá trị trung bình
    mean_L = np.mean(L)
    std_L = np.std(L)
    
    # Tạo mask grid (vùng có độ sáng gần trung bình, độ tương phản thấp)
    grid_mask = cv2.inRange(L, mean_L - 15, mean_L + 15)
    
    # Tìm edges của chữ viết (mực)
    edges = cv2.Canny(L, 50, 150)
    ink_mask = cv2.dilate(edges, np.ones((2,2), np.uint8), iterations=1)
    
    # Loại bỏ grid nhưng giữ ink
    final_mask = cv2.bitwise_and(grid_mask, cv2.bitwise_not(ink_mask))
    result = cv2.inpaint(img_bgr, final_mask, 3, cv2.INPAINT_NS)
    
    return result

def _frequency_domain_cleaner(gray: np.ndarray) -> np.ndarray:
    """Loại bỏ pattern tuần hoàn trong miền tần số"""
    rows, cols = gray.shape
    crow, ccol = rows//2, cols//2
    
    # FFT
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    
    # Tạo mask che các điểm sáng (grid pattern)
    mask = np.ones((rows, cols), np.uint8)
    
    # Che các điểm cách tâm 20-100 pixel (grid frequency)
    for r in range(crow-100, crow+100):
        for c in range(ccol-100, ccol+100):
            if 20 < abs(r-crow) < 100 or 20 < abs(c-ccol) < 100:
                if random.random() > 0.7:  # Che ngẫu nhiên
                    cv2.circle(mask, (c, r), 5, 0, -1)
    
    # Áp dụng mask
    fshift_filtered = fshift * mask
    f_ishift = np.fft.ifftshift(fshift_filtered)
    img_back = np.fft.ifft2(f_ishift)
    img_back = np.abs(img_back)
    
    return np.clip(img_back, 0, 255).astype(np.uint8)

# ========================= BINARIZATION TỐI ƯU CHO OCR =========================

def _smart_binarization_for_ocr(gray: np.ndarray) -> np.ndarray:
    """Binarization thông minh tối ưu cho OCR"""
    # Làm mờ nhẹ để giảm noise
    blurred = cv2.GaussianBlur(gray, (3, 3), 0)
    
    # Tăng cường độ tương phản bằng CLAHE
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    enhanced = clahe.apply(blurred)
    
    # Kết hợp adaptive threshold và Otsu
    adaptive = cv2.adaptiveThreshold(enhanced, 255, 
                                     cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY_INV, 31, 7)
    
    _, otsu = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    
    # Kết hợp 2 phương pháp
    combined = cv2.bitwise_or(adaptive, otsu)
    
    # Làm sạch noise nhỏ
    kernel = np.ones((2,2), np.uint8)
    cleaned = cv2.morphologyEx(combined, cv2.MORPH_CLOSE, kernel)
    cleaned = cv2.medianBlur(cleaned, 3)
    
    return cleaned

# ========================= OCR VỚI CONFIG TỐI ƯU =========================

def _ocr_optimized(img_bin: np.ndarray) -> Dict[str, Any]:
    """OCR với config tối ưu cho chữ viết tay toán học"""
    if pytesseract is None:
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}
    
    # Tesseract config tối ưu
    config = (
        '--oem 3 '  # LSTM engine
        '--psm 6 '  # Giả định khối văn bản thống nhất
        '-c tessedit_char_whitelist=0123456789+-xX*/:()=.,[]{} '
        '-c tessedit_do_invert=0 '
        '-c textord_min_linesize=2.0 '
        '-c textord_min_blob_size=3 '
        '-c textord_max_blob_size=100'
    )
    
    try:
        # Chuyển đổi ảnh nhị phân thành ảnh trắng đen chuẩn
        # Tesseract mong đợi chữ đen trên nền trắng
        img_for_ocr = cv2.bitwise_not(img_bin)
        
        data = pytesseract.image_to_data(img_for_ocr, 
                                         config=config, 
                                         output_type=pytesseract.Output.DICT)
        
        # Tính confidence trung bình
        confidences = [float(c)/100 for c in data['conf'] if int(c) > 0]
        avg_conf = np.mean(confidences) if confidences else 0.0
        
        # Ghép văn bản
        text = ' '.join([word for word, conf in zip(data['text'], data['conf']) 
                        if int(conf) > 0 and word.strip()])
        
        # Đếm toán tử
        digits = sum(c.isdigit() for c in text)
        ops = sum(c in '+-xX*/:' for c in text)
        eq = text.count('=')
        
        # Tính score (ưu tiên conf cao và có toán tử)
        score = min(1.0, avg_conf * 0.7 + min(digits/50, 0.3))
        
        return {
            "conf": float(avg_conf),
            "text": text,
            "digits": digits,
            "ops": ops,
            "eq": eq,
            "score": float(score)
        }
        
    except Exception as e:
        print(f"⚠️  OCR Error: {e}")
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}

# ========================= PROCESSOR CHÍNH V7 =========================

def process_image_v7(image_path: str, out_dir: str, debug: bool = True) -> Dict[str, Any]:
    """Xử lý ảnh với 3 kỹ thuật đột phá"""
    t_start = time.time()
    name = os.path.basename(image_path)
    
    # Đọc ảnh
    img = cv2.imread(image_path)
    if img is None:
        return {"image_name": name, "error": "Cannot read image", "decision": "RECAPTURE"}
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Tạo thư mục debug
    debug_dir = os.path.join(out_dir, "debug_v7")
    os.makedirs(debug_dir, exist_ok=True)
    
    results = []
    
    # NHÁNH 1: Adaptive Grid Killer
    t1 = time.time()
    cleaned1 = _adaptive_grid_killer_v2(gray)
    bin1 = _smart_binarization_for_ocr(cleaned1)
    ocr1 = _ocr_optimized(bin1)
    results.append({
        "branch": "A1",
        "ocr": ocr1,
        "time": time.time() - t1,
        "desc": "Adaptive Morphology"
    })
    
    # NHÁNH 2: Color Separation
    t2 = time.time()
    cleaned2_bgr = _color_separation_extreme(img)
    cleaned2 = cv2.cvtColor(cleaned2_bgr, cv2.COLOR_BGR2GRAY)
    bin2 = _smart_binarization_for_ocr(cleaned2)
    ocr2 = _ocr_optimized(bin2)
    results.append({
        "branch": "A2", 
        "ocr": ocr2,
        "time": time.time() - t2,
        "desc": "Color Separation"
    })
    
    # NHÁNH 3: Frequency Domain
    t3 = time.time()
    cleaned3 = _frequency_domain_cleaner(gray)
    bin3 = _smart_binarization_for_ocr(cleaned3)
    ocr3 = _ocr_optimized(bin3)
    results.append({
        "branch": "A3",
        "ocr": ocr3, 
        "time": time.time() - t3,
        "desc": "Frequency Domain"
    })
    
    # Lưu ảnh debug
    if debug:
        cv2.imwrite(os.path.join(debug_dir, f"{name}_A1_clean.png"), cleaned1)
        cv2.imwrite(os.path.join(debug_dir, f"{name}_A1_bin.png"), bin1)
        cv2.imwrite(os.path.join(debug_dir, f"{name}_A2_clean.png"), cleaned2)
        cv2.imwrite(os.path.join(debug_dir, f"{name}_A2_bin.png"), bin2)
        cv2.imwrite(os.path.join(debug_dir, f"{name}_A3_clean.png"), cleaned3)
        cv2.imwrite(os.path.join(debug_dir, f"{name}_A3_bin.png"), bin3)
    
    # Chọn kết quả tốt nhất
    best = None
    for r in results:
        ocr = r["ocr"]
        
        # Quyết định
        if ocr["conf"] >= 0.22 and ocr["digits"] >= 8 and ocr["ops"] >= 3:
            decision = "PASS_HARD"
        elif ocr["conf"] >= 0.12 and ocr["digits"] >= 8 and ocr["ops"] >= 3:
            decision = "PASS_SOFT"
        else:
            decision = "OLY_DENSE_ROUTE_4V10"
        
        item = {
            "image_name": name,
            "branch": r["branch"],
            "desc": r["desc"],
            "ocr_conf": ocr["conf"],
            "digits": ocr["digits"],
            "ops": ocr["ops"],
            "eq": ocr["eq"],
            "math_score": ocr["score"],
            "text": ocr["text"][:100],
            "decision": decision,
            "time_ms": r["time"] * 1000
        }
        
        if best is None or ocr["score"] > best["math_score"]:
            best = item
    
    best["total_time_ms"] = (time.time() - t_start) * 1000
    
    # Lưu kết quả riêng
    result_file = os.path.join(out_dir, f"{name}_result.json")
    with open(result_file, 'w', encoding='utf-8') as f:
        json.dump(best, f, ensure_ascii=False, indent=2)
    
    return best

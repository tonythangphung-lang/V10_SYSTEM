import cv2
import numpy as np
import os
import json
import pytesseract
from datetime import datetime

# CẤU HÌNH TESSERACT (Thầy hãy sửa đường dẫn này nếu Tesseract của thầy nằm chỗ khác)
# Ví dụ: r'C:\Program Files\Tesseract-OCR\tesseract.exe'
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# ==========================================================
# ENGINE: FFT ADAPTIVE + OCR SCAN (KMD V3)
# ==========================================================
def kill_grid_and_ocr_v3(img_path):
    img = cv2.imread(img_path, 0)
    if img is None: return None, 0, ""
    
    # 1. PHẪU THUẬT FFT (Diệt Grid)
    dft = np.fft.fft2(img)
    dft_shift = np.fft.fftshift(dft)
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    
    rows, cols = img.shape
    crow, ccol = rows // 2, cols // 2
    mask = np.ones((rows, cols), np.uint8)
    
    temp_spec = mag_spec.copy()
    temp_spec[crow-25:crow+25, ccol-25:ccol+25] = 0 
    thresh = np.percentile(temp_spec, 99.8)
    peaks = np.where(temp_spec > thresh)
    
    p_count = len(peaks[0])
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 5, 0, -1)
    
    fshift = dft_shift * mask
    img_back = np.abs(np.fft.ifft2(np.fft.ifftshift(fshift)))
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    
    # 2. TẠO NHỊ PHÂN SẠCH (Thresholding)
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 15, 8)
    
    # 3. OCR QUICK SCAN (Đọc toán)
    # Whitelist: Chỉ đọc số và các dấu toán học cơ bản
    custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789+-=x/ '
    try:
        ocr_text = pytesseract.image_to_string(final_bin, config=custom_config).strip()
    except:
        ocr_text = "ERROR_OCR_NOT_INSTALLED"
        
    return final_bin, p_count, ocr_text

# ==========================================================
# MAIN: CHIẾN DỊCH PHÁ NGHẼN PHASE 01
# ==========================================================
def execute_ultimate_v3():
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)

    summary_results = []
    print(f"\n{'='*50}\nKMD GEMINI V3: THE AI DESTROYER ACTIVATED\n{'='*50}")
    
    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        if not os.path.exists(path): continue
            
        processed_img, p_count, math_text = kill_grid_and_ocr_v3(path)
        
        if processed_img is not None:
            # Lưu ảnh kết quả
            cv2.imwrite(os.path.join(OUTPUT_DIR, f"FINAL_V3_{filename}"), processed_img)
            
            # Tính toán chỉ số "độ điên"
            digits_found = sum(c.isdigit() for c in math_text)
            ink_density = np.sum(processed_img == 255) / processed_img.size
            
            # Đánh giá kết quả (Logic: Nếu có số nghĩa là thắng)
            status = "WINNER" if digits_found >= 5 else "NEED_MORE_DRILL"
            
            data = {
                "file": filename,
                "grid_peaks": p_count,
                "ink_density": round(float(ink_density), 4),
                "ocr_result": math_text,
                "digits_count": digits_found,
                "status": status
            }
            summary_results.append(data)
            print(f"[{status}] {filename} -> OCR: {math_text[:30]}...")

    # XUẤT JSON SUMMARY - CHỨNG CỨ PHI THƯỜNG
    json_path = os.path.join(OUTPUT_DIR, 'summary_Gemini_V3_Ultimate.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(summary_results, f, indent=4, ensure_ascii=False)
    
    print(f"\n{'='*50}\nCHIẾN DỊCH HOÀN TẤT. FILE JSON ĐÃ SẴN SÀNG: \n{json_path}\n{'='*50}")

if __name__ == "__main__":
    execute_ultimate_v3()

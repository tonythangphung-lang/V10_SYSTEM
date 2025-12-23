import cv2
import numpy as np
import os
import json
import pytesseract

# Định danh: Gemini_V4_RECON_KMD
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def kill_grid_v4_ultimate(img_path):
    img = cv2.imread(img_path, 0)
    if img is None: return None, 0, ""
    
    # --- BƯỚC 1: FFT ADAPTIVE (Nhánh C - Tần số) ---
    dft_shift = np.fft.fftshift(np.fft.fft2(img))
    rows, cols = img.shape
    crow, ccol = rows // 2, cols // 2
    
    mask = np.ones((rows, cols), np.uint8)
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    temp_spec = mag_spec.copy()
    temp_spec[crow-35:crow+35, ccol-35:ccol+35] = 0 
    
    # Chỉ bắn hạ những đỉnh cực cao (99.9%), tránh bắn nhầm nét chữ
    thresh = np.percentile(temp_spec, 99.9)
    peaks = np.where(temp_spec > thresh)
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 3, 0, -1) 
    
    f_ishift = np.fft.ifftshift(dft_shift * mask)
    img_back = np.abs(np.fft.ifft2(f_ishift))
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    # --- BƯỚC 2: HỒI PHỤC NÉT CHỮ (Nhánh A - Hình học) ---
    # Dùng Sobel để lấy lại những nét chữ bị mờ do FFT
    grad_x = cv2.Sobel(res, cv2.CV_16S, 1, 0, ksize=3)
    grad_y = cv2.Sobel(res, cv2.CV_16S, 0, 1, ksize=3)
    abs_grad_x = cv2.convertScaleAbs(grad_x)
    abs_grad_y = cv2.convertScaleAbs(grad_y)
    grad_combined = cv2.addWeighted(abs_grad_x, 0.5, abs_grad_y, 0.5, 0)
    
    # Kết hợp ảnh FFT và ảnh Gradient để làm đậm nét chữ
    enhanced = cv2.addWeighted(res, 0.7, grad_combined, 0.3, 0)
    
    # Nhị phân hóa Adaptive với Block Size lớn hơn để tránh nhiễu Grid dư thừa
    final_bin = cv2.adaptiveThreshold(enhanced, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 25, 12)

    # Khử nhiễu đốm nhỏ (Salt & Pepper noise) sau khi hồi phục
    kernel_clean = np.ones((2,2), np.uint8)
    final_bin = cv2.morphologyEx(final_bin, cv2.MORPH_OPEN, kernel_clean)

    # --- BƯỚC 3: OCR ---
    custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789+-=x/ '
    ocr_text = pytesseract.image_to_string(final_bin, config=custom_config).strip()
    
    return final_bin, len(peaks[0]), ocr_text

def execute_v4_recon():
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)

    results = []
    print("\n--- GEMINI V4 RECON: THE REVENGE STARTING ---")

    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        if not os.path.exists(path): continue
            
        processed, p_count, text = kill_grid_v4_ultimate(path)
        
        if processed is not None:
            cv2.imwrite(os.path.join(OUTPUT_DIR, f"RECON_V4_{filename}"), processed)
            d_count = sum(c.isdigit() for c in text)
            
            # Tiêu chuẩn thắng: Có ít nhất 5 số hoặc có dấu toán học
            status = "WINNER" if d_count >= 5 or (len(text) > 3 and any(op in text for op in '+-x/=')) else "FAIL"
            
            results.append({
                "file": filename,
                "grid_peaks": p_count,
                "ocr": text,
                "digits": d_count,
                "status": status
            })
            print(f"[{status}] {filename} | OCR: {text[:20]}")

    with open(os.path.join(OUTPUT_DIR, 'summary_Gemini_V4.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    print("\n--- CHIẾN DỊCH V4 HOÀN TẤT: KIỂM TRA SUMMARY_GEMINI_V4.JSON ---")

if __name__ == "__main__":
    execute_v4_recon()

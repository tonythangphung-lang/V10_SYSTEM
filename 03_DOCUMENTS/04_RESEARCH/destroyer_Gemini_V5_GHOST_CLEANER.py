import cv2
import numpy as np
import os
import json
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def kill_grid_v5_ghost(img_path):
    img = cv2.imread(img_path)
    if img is None: return None, 0, ""
    
    # --- BƯỚC 1: CHIẾN THUẬT KÊNH MÀU (Nhánh B) ---
    # Tách kênh Green - nơi lưới ô-ly yếu thế nhất trước mực bút bi
    b, g, r = cv2.split(img)
    
    # --- BƯỚC 2: FFT ADAPTIVE TRÊN KÊNH TỐI ƯU (Nhánh C) ---
    dft_shift = np.fft.fftshift(np.fft.fft2(g))
    rows, cols = g.shape
    crow, ccol = rows // 2, cols // 2
    
    mask = np.ones((rows, cols), np.uint8)
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    
    # Dò tìm Grid Peaks cực đoan
    temp_spec = mag_spec.copy()
    temp_spec[crow-40:crow+40, ccol-40:ccol+40] = 0 
    thresh = np.percentile(temp_spec, 99.95) # Siết cực chặt
    peaks = np.where(temp_spec > thresh)
    
    for y, x in zip(peaks[0], peaks[1]):
        # Đục lỗ siêu nhỏ (size 2) để không làm đứt nét chữ
        cv2.circle(mask, (x, y), 2, 0, -1) 
    
    f_ishift = np.fft.ifftshift(dft_shift * mask)
    img_back = np.abs(np.fft.ifft2(f_ishift))
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    # --- BƯỚC 3: NHỊ PHÂN HÓA ĐA TẦNG (Multi-threshold) ---
    # Dùng CLAHE để cân bằng sáng (trị ca IMG_016)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    res = clahe.apply(res)
    
    # Nhị phân hóa sâu
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 31, 15)

    # --- BƯỚC 4: KẾT NỐI LINH HỒN CHỮ (Dilation dọc) ---
    # Vì dấu (-) hay bị đứt, ta dùng kernel ngang để nối lại
    kernel_h = np.ones((1, 3), np.uint8)
    final_bin = cv2.dilate(final_bin, kernel_h, iterations=1)

    # --- BƯỚC 5: OCR ---
    custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789+-=x/ '
    ocr_text = pytesseract.image_to_string(final_bin, config=custom_config).strip()
    
    return final_bin, len(peaks[0]), ocr_text

def execute_v5_ghost():
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)
    
    results = []
    print("\n--- GEMINI V5: GHOST CLEANER ACTIVATED ---")
    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        if not os.path.exists(path): continue
        processed, p_count, text = kill_grid_v5_ghost(path)
        if processed is not None:
            cv2.imwrite(os.path.join(OUTPUT_DIR, f"GHOST_V5_{filename}"), processed)
            d_count = sum(c.isdigit() for c in text)
            status = "WINNER" if d_count >= 5 else "FAIL"
            results.append({"file": filename, "ocr": text, "status": status})
            print(f"[{status}] {filename} -> {text[:15]}")
            
    with open(os.path.join(OUTPUT_DIR, 'summary_Gemini_V5.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    execute_v5_ghost()

import cv2
import numpy as np
import os
import json
import pytesseract

# CẤU HÌNH TESSERACT
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def kill_grid_v6_apex(img_path):
    img = cv2.imread(img_path)
    if img is None: return None, 0, ""
    
    # --- BƯỚC 1: MAX-CONTRAST FUSION (Giữ mực mọi màu) ---
    # Lấy giá trị nhỏ nhất giữa 3 kênh để mực hiện rõ nhất trên nền trắng
    gray = np.min(img, axis=2) 
    
    # --- BƯỚC 2: FFT NOTCH FILTER ADAPTIVE ---
    dft = np.fft.fft2(gray)
    dft_shift = np.fft.fftshift(dft)
    
    rows, cols = gray.shape
    crow, ccol = rows // 2, cols // 2
    mask = np.ones((rows, cols), np.uint8)
    
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    temp_spec = mag_spec.copy()
    temp_spec[crow-45:crow+45, ccol-45:ccol+45] = 0 
    
    # Tính toán ngưỡng dựa trên Sigma (Toán học xác suất)
    std_val = np.std(temp_spec)
    mean_val = np.mean(temp_spec)
    thresh = mean_val + 5 * std_val 
    
    peaks = np.where(temp_spec > thresh)
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 2, 0, -1)
    
    # Nghịch đảo FFT
    f_ishift = np.fft.ifftshift(dft_shift * mask)
    img_back = np.abs(np.fft.ifft2(f_ishift))
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    # --- BƯỚC 3: PHỤC HỒI NÉT CHỮ & KHỬ NHIỄU ---
    # Dùng Closing để nối các điểm đứt quãng siêu nhỏ
    kernel_recon = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    res = cv2.morphologyEx(res, cv2.MORPH_CLOSE, kernel_recon)
    
    # Nhị phân hóa Adaptive với vùng nhìn rộng (Block size 51)
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 51, 15)

    # Khử nhiễu đốm bằng Median Blur
    final_bin = cv2.medianBlur(final_bin, 3)

    # --- BƯỚC 4: OCR VỚI CHẾ ĐỘ THĂM DÒ (PSM 11) ---
    # PSM 11 cực mạnh khi các con số nằm rời rạc
    custom_config = r'--oem 3 --psm 11 -c tessedit_char_whitelist=0123456789+-=x/ '
    try:
        ocr_text = pytesseract.image_to_string(final_bin, config=custom_config).strip()
    except:
        ocr_text = "OCR_ERROR"
        
    return final_bin, len(peaks[0]), ocr_text

def execute_v6_apex():
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    results = []
    print(f"\n{'='*50}\nKMD GEMINI V6: APEX PREDATOR STARTING\n{'='*50}")

    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        
        if not os.path.exists(path):
            print(f"[SKIP] Không tìm thấy {filename}")
            continue
            
        print(f"[*] Đang săn mồi: {filename}...", end=" ", flush=True)
        
        processed, p_count, text = kill_grid_v6_apex(path)
        
        if processed is not None:
            cv2.imwrite(os.path.join(OUTPUT_DIR, f"APEX_V6_{filename}"), processed)
            d_count = sum(c.isdigit() for c in text)
            
            # Tiêu chuẩn thắng: Có số hoặc dấu toán học
            status = "WINNER" if d_count >= 1 or any(op in text for op in '+-x/=') else "FAIL"
            
            results.append({
                "file": filename,
                "grid_peaks": p_count,
                "ocr": text.replace('\n', ' '),
                "status": status
            })
            print(f"DONE! -> Status: {status}")
        else:
            print("FAILED (Read Error)")

    # XUẤT JSON BÁO CÁO
    json_path = os.path.join(OUTPUT_DIR, 'summary_Gemini_V6_Apex.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    
    print(f"\n{'='*50}\nCHIẾN DỊCH V6 HOÀN TẤT!\nJSON BÁO CÁO: {json_path}\n{'='*50}")

if __name__ == "__main__":
    execute_v6_apex()

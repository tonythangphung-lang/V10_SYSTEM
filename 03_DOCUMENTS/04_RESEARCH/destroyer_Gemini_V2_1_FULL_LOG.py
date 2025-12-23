import cv2
import numpy as np
import os
import json
from datetime import datetime

# ==========================================================
# ENGINE: FFT ADAPTIVE GEMINI V2.1 (KMD)
# ==========================================================
def kill_grid_adaptive_gemini_v2_1(img_path):
    img = cv2.imread(img_path, 0)
    if img is None: return None, 0
    
    # Biến đổi FFT
    dft = np.fft.fft2(img)
    dft_shift = np.fft.fftshift(dft)
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    
    rows, cols = img.shape
    crow, ccol = rows // 2, cols // 2
    mask = np.ones((rows, cols), np.uint8)
    
    # Dò tìm và triệt tiêu Peak của lưới
    temp_spec = mag_spec.copy()
    temp_spec[crow-25:crow+25, ccol-25:ccol+25] = 0 
    thresh = np.percentile(temp_spec, 99.8)
    peaks = np.where(temp_spec > thresh)
    
    peak_count = len(peaks[0])
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 5, 0, -1)
    
    # Nghịch đảo FFT
    fshift = dft_shift * mask
    f_ishift = np.fft.ifftshift(fshift)
    img_back = np.abs(np.fft.ifft2(f_ishift))
    
    # Hậu xử lý
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 15, 8)
    
    return final_bin, peak_count

# ==========================================================
# MAIN EXECUTION WITH JSON SUMMARY
# ==========================================================
def execute_destruction_v2_1():
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    summary_results = []
    print("--- KMD DESTROYER V2.1: DATA LOGGING ACTIVATED ---")
    
    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        
        if not os.path.exists(path): continue
            
        processed_img, p_count = kill_grid_adaptive_gemini_v2_1(path)
        
        if processed_img is not None:
            # 1. Lưu ảnh kết quả
            out_name = f"DESTORYER_Gemini_V2_1_{filename}"
            cv2.imwrite(os.path.join(OUTPUT_DIR, out_name), processed_img)
            
            # 2. Tính toán Metric quan trọng
            ink_ratio = np.sum(processed_img == 255) / processed_img.size
            
            # Thu thập dữ liệu cho JSON
            data = {
                "id": i,
                "file": filename,
                "grid_peaks_detected": p_count,
                "ink_density": round(float(ink_ratio), 4),
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "engine": "Gemini_V2.1_KMD"
            }
            summary_results.append(data)
            print(f"[OK] {filename} | Peaks: {p_count} | Ink: {data['ink_density']}")

    # XUẤT FILE JSON TỔNG HỢP
    json_path = os.path.join(OUTPUT_DIR, 'summary_Gemini_V2.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(summary_results, f, indent=4, ensure_ascii=False)
    
    print(f"\n[DONE] Đã xuất file tổng hợp tại: {json_path}")

if __name__ == "__main__":
    execute_destruction_v2_1()

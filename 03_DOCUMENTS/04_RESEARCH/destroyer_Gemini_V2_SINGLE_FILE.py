import cv2
import numpy as np
import os

# ==========================================================
# ENGINE: FFT ADAPTIVE GEMINI V2 (KMD)
# ==========================================================
def kill_grid_adaptive_gemini_v2(img_path):
    # Đọc ảnh xám
    img = cv2.imread(img_path, 0)
    if img is None: 
        return None
    
    # 1. Biến đổi Fourier (FFT)
    dft = np.fft.fft2(img)
    dft_shift = np.fft.fftshift(dft)
    
    # Tính phổ biên độ để phân tích
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    
    rows, cols = img.shape
    crow, ccol = rows // 2, cols // 2
    
    # 2. Tạo Mask Notch tự động
    mask = np.ones((rows, cols), np.uint8)
    
    # Copy phổ để dò tìm peak, loại bỏ vùng tâm (tần số thấp của chữ)
    temp_spec = mag_spec.copy()
    r_core = 20 # Bán kính vùng lõi chữ cần giữ lại
    temp_spec[crow-r_core:crow+r_core, ccol-r_core:ccol+r_core] = 0
    
    # Tìm các điểm sáng nhất (tần số của lưới ô-ly)
    # Lấy ngưỡng 99.9 percentile
    thresh = np.percentile(temp_spec, 99.9)
    peaks = np.where(temp_spec > thresh)
    
    # Đục lỗ (Notch) vào các vị trí lưới
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 4, 0, -1)
    
    # 3. Nghịch đảo FFT về lại ảnh
    fshift = dft_shift * mask
    f_ishift = np.fft.ifftshift(fshift)
    img_back = np.fft.ifft2(f_ishift)
    img_back = np.abs(img_back)
    
    # 4. Hậu xử lý: Chuẩn hóa và Threshold
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    # Dùng Adaptive Threshold để tách chữ ra khỏi nền sau khi đã sạch lưới
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 15, 8)
    
    return final_bin

# ==========================================================
# MAIN EXECUTION
# ==========================================================
def execute_destruction_v2():
    # CẤU HÌNH ĐƯỜNG DẪN (Thầy kiểm tra kỹ 2 dòng này)
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"[*] Đã tạo thư mục output: {OUTPUT_DIR}")

    print("--- KMD DESTROYER V2 STARTING ---")
    
    found_any = False
    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        
        if not os.path.exists(path):
            continue
            
        found_any = True
        # Triển khai thuật toán
        result = kill_grid_adaptive_gemini_v2(path)
        
        if result is not None:
            out_name = f"DESTORYER_Gemini_V2_{filename}"
            save_path = os.path.join(OUTPUT_DIR, out_name)
            cv2.imwrite(save_path, result)
            print(f"[SUCCESS] -> {filename} processed.")
        else:
            print(f"[ERROR] -> Could not process {filename}")
            
    if not found_any:
        print(f"[ALERT] Không tìm thấy ảnh nào tại {INPUT_DIR}. Thầy kiểm tra lại đường dẫn!")

if __name__ == "__main__":
    execute_destruction_v2()

import cv2
import numpy as np

def kill_grid_adaptive_gemini_v2(img_path):
    # Đọc ảnh xám
    img = cv2.imread(img_path, 0)
    if img is None: return None
    
    # 1. Chuyển sang miền tần số (FFT)
    dft = np.fft.fft2(img)
    dft_shift = np.fft.fftshift(dft)
    
    # Tính phổ biên độ (Magnitude Spectrum) để "nhìn" thấy lưới
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    
    rows, cols = img.shape
    crow, ccol = rows // 2, cols // 2
    
    # 2. MÁY TỰ DÒ GRID (Hủy diệt AI khác ở đây)
    # Tìm các điểm sáng nhất trên phổ (không tính vùng tâm trung tâm)
    mask = np.ones((rows, cols), np.uint8)
    
    # Quét các vùng có khả năng chứa Peak của lưới ô-ly
    # Ta tìm các điểm có năng lượng cao bất thường trong dải tần số đặc trưng
    temp_spec = mag_spec.copy()
    temp_spec[crow-10:crow+10, ccol-10:ccol+10] = 0 # Loại bỏ vùng tần số thấp (chữ)
    
    # Lấy top các điểm sáng nhất (thường là các giao điểm ô-ly)
    thresh = np.percentile(temp_spec, 99.9) # Chỉ lấy 0.1% điểm sáng nhất
    peaks = np.where(temp_spec > thresh)
    
    # 3. Đục Notch (Notch Filtering)
    for y, x in zip(peaks[0], peaks[1]):
        # Đục một lỗ nhỏ tại mỗi đỉnh tần số của lưới
        cv2.circle(mask, (x, y), 5, 0, -1)
    
    # 4. Nghịch đảo FFT
    fshift = dft_shift * mask
    f_ishift = np.fft.ifftshift(fshift)
    img_back = np.fft.ifft2(f_ishift)
    img_back = np.abs(img_back)
    
    # Chuẩn hóa và làm nét (Sharpening) để chữ nổi bật hơn
    res = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    res = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                cv2.THRESH_BINARY_INV, 11, 2)
    
    return res

import cv2
import numpy as np
import os
import json
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def kill_grid_v6_apex(img_path):
    img = cv2.imread(img_path)
    if img is None: return None, 0, ""
    
    # --- BƯỚC 1: MAX-CONTRAST FUSION (Sửa lỗi IMG_002) ---
    # Lấy kênh màu có độ tương phản cao nhất tại mỗi vị trí pixel
    # Điều này giúp giữ lại mọi loại mực (đen, tím, xanh)
    gray = np.min(img, axis=2) 
    
    # --- BƯỚC 2: FFT NOTCH FILTER CẢI TIẾN ---
    dft_shift = np.fft.fftshift(np.fft.fft2(gray))
    rows, cols = gray.shape
    crow, ccol = rows // 2, cols // 2
    mask = np.ones((rows, cols), np.uint8)
    
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    temp_spec = mag_spec.copy()
    temp_spec[crow-45:crow+45, ccol-45:ccol+45] = 0 
    
    # Dùng Threshold động dựa trên độ lệch chuẩn (Sigma)
    std_val = np.std(temp_spec)
    mean_val = np.mean(temp_spec)
    thresh = mean_val + 5 * std_val # Toán học xác suất để tìm grid peaks
    
    peaks = np.where(temp_spec > thresh)
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 2, 0, -1)
    
    res = np.abs(np.fft.ifft2(np.fft.ifftshift(dft_shift * mask)))
    res = cv2.normalize(res, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    # --- BƯỚC 3: PHỤC HỒI NÉT CHỮ BẰNG TOÁN HÌNH THÁI (Nhánh A) ---
    # Dùng kỹ thuật "Closing" để nối các điểm đứt quãng siêu nhỏ
    kernel_recon = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    res = cv2.morphologyEx(res, cv2.MORPH_CLOSE, kernel_recon)
    
    # Nhị phân hóa với phân đoạn cực lớn (Block size 51)
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 51, 15)

    # Khử nhiễu trắng (các đốm li ti còn sót lại của grid)
    final_bin = cv2.medianBlur(final_bin, 3)

    # --- BƯỚC 4: OCR VỚI PSM 11 (Tự tìm vùng văn bản) ---
    # Thay đổi PSM từ 6 sang 11 để đọc các con số nằm rải rác tốt hơn
    custom_config = r'--oem 3 --psm 11 -c tessedit_char_whitelist=0123456789+-=x/ '
    ocr_text = pytesseract.image_to_string(final_bin, config=custom_config).strip()
    
    return final_bin, len(peaks[0]), ocr_text

# ... (Hàm execute tương tự bản V5)

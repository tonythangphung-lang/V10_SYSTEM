import cv2
import numpy as np
import os
import json
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def check_logic(text):
    valid_eqs = []
    lines = text.split('\n')
    for line in lines:
        line = line.replace('x', '*').replace(':', '/').strip()
        if '=' not in line: continue
        try:
            parts = line.split('=')
            lhs = eval(re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0]))
            rhs = eval(re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1]))
            if abs(lhs - rhs) < 1e-5: valid_eqs.append(f"{lhs}=={rhs}")
        except: pass
    return valid_eqs

def engine_v10(img_path):
    img = cv2.imread(img_path)
    gray = np.min(img, axis=2)
    
    # 1. KHỬ GRID THEO PHƯƠNG PHÁP LAI (ADN Grok + KMD)
    # Tìm vùng chữ bằng Lasso để tránh xóa nhầm
    thresh_ink = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)
    h_proj = np.sum(thresh_ink, axis=1)
    v_proj = np.sum(thresh_ink, axis=0)
    
    # Xác định vị trí lưới (ADN Grok)
    h_peaks = np.where(h_proj > np.mean(h_proj) + 1.2*np.std(h_proj))[0]
    v_peaks = np.where(v_proj > np.mean(v_proj) + 1.2*np.std(v_proj))[0]
    
    res = gray.copy()
    for p in h_peaks: res[max(0, p-1):min(res.shape[0], p+1), :] = 255
    for p in v_peaks: res[:, max(0, p-1):min(res.shape[1], p+1)] = 255
    
    # 2. LÀM MỊN (ADN Grok)
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 25, 12)
    final_bin = cv2.medianBlur(final_bin, 3)

    # 3. OCR & KPI (ADN Thầy yêu cầu)
    data = pytesseract.image_to_data(final_bin, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(confs)/100 if confs else 0
    
    ocr_text = pytesseract.image_to_string(final_bin, config='--psm 6').strip()
    valid_eqs = check_logic(ocr_text)
    digits = sum(c.isdigit() for c in ocr_text)
    ops = sum(1 for c in ocr_text if c in '+-*/=')
    
    # Quy tắc quyết định (DoD)
    status = "FAIL"
    if avg_conf >= 0.22 and digits >= 8 and ops >= 3 and len(valid_eqs) >= 3: status = "PASS_HARD"
    elif avg_conf >= 0.12 and digits >= 8 and ops >= 3 and len(valid_eqs) >= 1: status = "PASS_SOFT"
    
    return status, avg_conf, digits, ops, len(valid_eqs), valid_eqs, final_bin

def main():
    print("\n" + "="*60 + "\nKMD V10: THE FINAL HYBRID (ADN GROK + KMD_V7)\n" + "="*60)
    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(r"D:\V10_SYSTEM\sample_images", filename)
        if not os.path.exists(path): continue
        
        st, conf, d, o, eq_v, v_list, out_img = engine_v10(path)
        
        # IN KPI RA TERMINAL THEO Ý THẦY
        print(f"--- {filename} ---")
        print(f"ocr_conf     : {conf:.3f}")
        print(f"digits       : {d}")
        print(f"ops          : {o}")
        print(f"valid_eq     : {eq_v}")
        print(f"decision     : {st}")
        if v_list: print(f"logic_check  : {v_list}")
        print("-" * 30)

if __name__ == "__main__":
    main()

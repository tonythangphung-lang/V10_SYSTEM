import cv2
import numpy as np
import os
import json
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def check_logic_strict(text):
    valid_eqs = []
    # Sửa lỗi OCR trước khi kiểm tra
    text = text.replace('l', '1').replace('I', '1').replace('Z', '2').replace('S', '5')
    text = text.replace('O', '0').replace('G', '6').replace('B', '8').replace('s', '5')
    
    lines = text.split('\n')
    for line in lines:
        line = line.replace('x', '*').replace(':', '/').strip()
        if '=' not in line: continue
        try:
            parts = line.split('=')
            # Lọc sạch vế trái/phải chỉ giữ lại toán tử và số
            l_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0])
            r_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1])
            if not l_str or not r_str: continue
            
            if abs(eval(l_str) - eval(r_str)) < 1e-5:
                valid_eqs.append(f"{l_str}={r_str}")
        except: pass
    return valid_eqs

def engine_v15_rectifier(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # 1. TÁCH BIỆT MÀU SẮC (Sức mạnh PRO)
    # Chuyển sang LAB để bắt lưới xanh
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2Lab)
    l, a, b_chan = cv2.split(lab)
    
    # Kênh b_chan chứa thông tin vàng-xanh (rất mạnh để tách lưới ô ly xanh)
    # Dùng kênh l (lightness) để lấy mực đậm
    _, mask_ink = cv2.threshold(l, 100, 255, cv2.THRESH_BINARY_INV)
    
    # 2. KHỬ GRID BẰNG HÌNH THÁI HỌC CỰC ĐOAN
    kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1))
    kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 25))
    
    grid_h = cv2.morphologyEx(mask_ink, cv2.MORPH_OPEN, kernel_h)
    grid_v = cv2.morphologyEx(mask_ink, cv2.MORPH_OPEN, kernel_v)
    
    # Loại bỏ grid khỏi mask mực
    mask_ink = cv2.subtract(mask_ink, cv2.bitwise_or(grid_h, grid_v))
    
    # 3. SAUVOLA-LIKE THRESHOLDING (Cứu ảnh bóng gương 015, 016)
    # Thay vì Sauvola phức tạp, ta dùng Adaptive Gaussian với Window size lớn
    final_bin = cv2.adaptiveThreshold(mask_ink, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY, 25, 8)

    # 4. OCR SNIPER
    # Phóng to ảnh để Tesseract dễ đọc các ảnh nhỏ (013, 014)
    upscaled = cv2.resize(final_bin, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)
    
    # Invert về Chữ đen - Nền trắng
    ocr_input = cv2.bitwise_not(upscaled)
    
    # Dùng PSM 6 (Single block of text) cho ảnh 001-010 
    # và PSM 11 (Sparse text) cho ảnh 011-016
    ocr_text = pytesseract.image_to_string(ocr_input, config='--psm 6 --oem 3')
    
    valid_eqs = check_logic_strict(ocr_text)
    
    # Đánh giá KPI
    data = pytesseract.image_to_data(ocr_input, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(confs)/100 if confs else 0
    digits = sum(c.isdigit() for c in ocr_text)
    ops = sum(1 for c in ocr_text if c in '+-*/=')
    
    status = "FAIL"
    if avg_conf >= 0.20 and digits >= 8 and len(valid_eqs) >= 1:
        status = "PASS_SOFT"
    if avg_conf >= 0.25 and digits >= 10 and len(valid_eqs) >= 3:
        status = "PASS_HARD"
        
    return status, avg_conf, digits, ops, len(valid_eqs), valid_eqs, ocr_input

def main():
    IN_DIR = r"D:\V10_SYSTEM\sample_images"
    OUT_DIR = r"D:\V10_SYSTEM\PHASE01_V6_1\output"
    if not os.path.exists(OUT_DIR): os.makedirs(OUT_DIR)
    
    report = []
    print("\n" + "="*60 + "\nKMD V15: THE RECTIFIER (LAB Space & Color Sieve)\n" + "="*60)
    
    for i in range(1, 17):
        fname = f"IMG_{i:03d}.jpg"
        path = os.path.join(IN_DIR, fname)
        if not os.path.exists(path): continue
        
        st, conf, d, o, n_eq, v_list, out_img = engine_v15_rectifier(path)
        cv2.imwrite(os.path.join(OUT_DIR, f"RECTIFIER_V15_{fname}"), out_img)
        
        print(f"[*] {fname} -> {st} | Conf: {conf:.3f} | Eqs: {n_eq}")
        if v_list: print(f"    Logic: {v_list[0]}")
        
        report.append({
            "file": fname, "status": st, "ocr_conf": round(conf, 3),
            "digits": d, "ops": o, "valid_equations": n_eq, "LHS_vs_RHS": v_list
        })

    with open(os.path.join(OUT_DIR, 'summary_Gemini_V15.json'), 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    main()

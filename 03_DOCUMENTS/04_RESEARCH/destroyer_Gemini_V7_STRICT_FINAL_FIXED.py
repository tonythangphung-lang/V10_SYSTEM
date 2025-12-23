import cv2
import numpy as np
import os
import json
import pytesseract
import re

# CẤU HÌNH TESSERACT
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def check_logic(line):
    # Làm sạch dòng văn bản để bóc tách phép tính
    clean_line = line.replace('x', '*').replace(':', '/').replace(' ', '')
    if '=' not in clean_line: return None
    
    try:
        parts = clean_line.split('=')
        if len(parts) != 2: return None
        
        # Chỉ giữ lại các ký tự toán học hợp lệ để tránh lỗi eval
        lhs_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0])
        rhs_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1])
        
        if not lhs_str or not rhs_str: return None
        
        lhs_val = eval(lhs_str)
        rhs_val = eval(rhs_str)
        
        is_consistent = abs(lhs_val - rhs_val) < 1e-5
        return f"{lhs_val} == {rhs_val} ({is_consistent})"
    except:
        return "PARSE_ERROR"

def kill_grid_v7_logic(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # --- PHẦN 1: XỬ LÝ ẢNH APEX (ĐỘNG CƠ) ---
    gray = np.min(img, axis=2)
    dft_shift = np.fft.fftshift(np.fft.fft2(gray))
    rows, cols = gray.shape
    crow, ccol = rows // 2, cols // 2
    
    mask = np.ones((rows, cols), np.uint8)
    mag_spec = 20 * np.log(np.abs(dft_shift) + 1)
    temp_spec = mag_spec.copy()
    temp_spec[crow-45:crow+45, ccol-45:ccol+45] = 0
    
    thresh = np.mean(temp_spec) + 5 * np.std(temp_spec)
    peaks = np.where(temp_spec > thresh)
    for y, x in zip(peaks[0], peaks[1]):
        cv2.circle(mask, (x, y), 2, 0, -1)
    
    res = np.abs(np.fft.ifft2(np.fft.ifftshift(dft_shift * mask)))
    res = cv2.normalize(res, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    
    # Hồi phục nét và nhị phân hóa
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    res = cv2.morphologyEx(res, cv2.MORPH_CLOSE, kernel)
    final_bin = cv2.adaptiveThreshold(res, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 51, 15)
    final_bin = cv2.medianBlur(final_bin, 3)

    # --- PHẦN 2: OCR & LOGIC CHECK ---
    data = pytesseract.image_to_data(final_bin, output_type=pytesseract.Output.DICT)
    conf_list = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(conf_list) / 100 if conf_list else 0
    
    ocr_text = pytesseract.image_to_string(final_bin, config=r'--psm 6').strip()
    lines = ocr_text.split('\n')
    
    logic_results = []
    consistent_count = 0
    for line in lines:
        if '=' in line:
            res_logic = check_logic(line)
            if res_logic:
                logic_results.append({line.strip(): res_logic})
                if "(True)" in res_logic: consistent_count += 1

    # --- PHẦN 3: ĐỐI CHIẾU KPI ---
    digits = sum(c.isdigit() for c in ocr_text)
    ops = sum(1 for c in ocr_text if c in '+-*/=')
    
    status = "FAIL"
    if avg_conf >= 0.22 and digits >= 8 and ops >= 3 and consistent_count >= 3:
        status = "PASS_HARD"
    elif avg_conf >= 0.12 and digits >= 8 and ops >= 3 and consistent_count >= 1:
        status = "PASS_SOFT"
        
    return {
        "status": status,
        "ocr_conf": round(avg_conf, 3),
        "digits": digits,
        "ops": ops,
        "valid_equations": consistent_count,
        "LHS_vs_RHS": logic_results,
        "ocr_raw": ocr_text.replace('\n', ' | ')
    }, final_bin

def main():
    INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
    OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)

    final_report = []
    print("\n" + "="*50 + "\nKMD V7: STRICT LOGIC VALIDATION\n" + "="*50)

    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        if not os.path.exists(path): continue
        
        print(f"[*] Đang kiểm định: {filename}...", end=" ", flush=True)
        result_data, processed_img = kill_grid_v7_logic(path)
        
        if result_data:
            cv2.imwrite(os.path.join(OUTPUT_DIR, f"STRICT_V7_{filename}"), processed_img)
            result_data["file"] = filename
            final_report.append(result_data)
            print(f"DONE! Status: {result_data['status']}")

    with open(os.path.join(OUTPUT_DIR, 'summary_Gemini_V7_Strict.json'), 'w', encoding='utf-8') as f:
        json.dump(final_report, f, indent=4, ensure_ascii=False)
    print("\n" + "="*50 + "\nBÁO CÁO ĐÃ XUẤT: summary_Gemini_V7_Strict.json\n" + "="*50)

if __name__ == "__main__":
    main()

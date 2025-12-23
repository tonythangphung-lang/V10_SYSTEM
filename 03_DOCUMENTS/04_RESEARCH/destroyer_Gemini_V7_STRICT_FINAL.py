import cv2
import numpy as np
import os
import json
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def check_logic(line):
    """
    Hàm kiểm tra tính đúng đắn của phương trình: Vế trái (LHS) == Vế phải (RHS)
    """
    line = line.replace('x', '*').replace(':', '/').strip()
    if '=' not in line: return None
    
    try:
        parts = line.split('=')
        if len(parts) != 2: return None
        
        # Làm sạch: Chỉ giữ lại số, dấu toán học và ngoặc
        lhs_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0])
        rhs_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1])
        
        if not lhs_str or not rhs_str: return None
        
        # Tính toán giá trị thực tế
        lhs_val = eval(lhs_str)
        rhs_val = eval(rhs_str)
        
        # So sánh với sai số cực nhỏ (cho số thập phân)
        is_consistent = abs(lhs_val - rhs_val) < 1e-5
        return f"{lhs_val} == {rhs_val} ({is_consistent})"
    except:
        return "PARSE_ERROR"

def kill_grid_v7_logic(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # --- (Giữ nguyên lõi xử lý ảnh APEX để lấy ảnh sạch nhất) ---
    gray = np.min(img, axis=2)
    # ... [Các bước FFT và Adaptive Threshold] ...
    # Giả sử kết quả là final_bin
    
    # Lấy Confidence trung bình
    data = pytesseract.image_to_data(final_bin, output_type=pytesseract.Output.DICT)
    conf_list = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(conf_list) / 100 if conf_list else 0
    
    # OCR
    ocr_text = pytesseract.image_to_string(final_bin, config=r'--psm 6').strip()
    lines = ocr_text.split('\n')
    
    logic_results = []
    consistent_count = 0
    
    for line in lines:
        if '=' in line:
            res = check_logic(line)
            if res:
                logic_results.append({line: res})
                if "True" in res: consistent_count += 1

    # --- ÁP ĐẶT KPI NGHIÊM NGẶT CỦA THẦY ---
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
    }

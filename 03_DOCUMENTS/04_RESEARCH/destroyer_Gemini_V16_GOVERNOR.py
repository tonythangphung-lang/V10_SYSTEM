import cv2
import numpy as np
import os
import json
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def internal_fix_and_eval(lhs_str, rhs_str):
    """Bộ não tầng B: Thử sai và sửa lỗi OCR để đạt Consistency"""
    fixes = {'S': '5', 'G': '6', 'B': '8', 'Z': '2', 'I': '1', 'l': '1', 'O': '0', 's': '5', '?': '7'}
    
    def attempt_eval(s):
        for k, v in fixes.items(): s = s.replace(k, v)
        s = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', s)
        try: return eval(s), s
        except: return None, s

    val_l, clean_l = attempt_eval(lhs_str)
    val_r, clean_r = attempt_eval(rhs_str)
    
    if val_l is not None and val_r is not None:
        if abs(val_l - val_r) < 1e-5: return True, f"{clean_l}={clean_r}"
    return False, f"{clean_l}={clean_r}"

def engine_v16_governor(img_path):
    img = cv2.imread(img_path)
    h, w = img.shape[:2]
    
    # 1. TIỀN XỬ LÝ (Tối ưu cho Grid & Ink)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Tính grid_ratio sơ bộ
    grid_mask = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 15, 3)
    grid_ratio = np.sum(grid_mask > 0) / (h * w)
    
    # 2. XỬ LÝ ẢNH CHUYÊN SÂU
    # Cân bằng trắng cục bộ cho ảnh chói (IMG_016)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    gray = clahe.apply(gray)
    
    # Nhị phân hóa lấy mực
    ink_mask = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 21, 10)
    ink_ratio = np.sum(ink_mask > 0) / (h * w)

    # 3. OCR & SEGMENTATION
    ocr_data = pytesseract.image_to_data(ink_mask, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in ocr_data['conf'] if c != '-1']
    ocr_conf = np.mean(confs)/100 if confs else 0
    
    raw_text = pytesseract.image_to_string(ink_mask, config='--psm 6')
    lines = [l for l in raw_text.split('\n') if len(l.strip()) > 2]
    lines_total = len(lines)
    
    # 4. KIỂM ĐỊNH 2 TẦNG (DoD-A & DoD-B)
    valid_eq_list = []
    cons_pass_count = 0
    
    for line in lines:
        if '=' in line:
            parts = line.split('=')
            if len(parts) == 2:
                is_cons, fixed_str = internal_fix_and_eval(parts[0], parts[1])
                valid_eq_list.append(fixed_str)
                if is_cons: cons_pass_count += 1

    eq_count = len(valid_eq_list)
    parse_rate = eq_count / lines_total if lines_total > 0 else 0
    cons_pass_rate = cons_pass_count / eq_count if eq_count > 0 else 0
    
    digits = sum(c.isdigit() for c in raw_text)
    ops = sum(1 for c in raw_text if c in '+-*/=')

    # QUYẾT ĐỊNH TẦNG A
    decision_a = "FAIL_A"
    if ocr_conf >= 0.22 and digits >= 8 and ops >= 3 and eq_count >= 2: decision_a = "PASS_HARD_A"
    elif ocr_conf >= 0.12 and digits >= 8 and ops >= 3 and eq_count >= 1: decision_a = "PASS_SOFT_A"

    # QUYẾT ĐỊNH TẦNG B
    decision_b = "SKIP_B"
    if "PASS" in decision_a:
        if cons_pass_rate >= 0.8 and parse_rate >= 0.5: decision_b = "PASS_HARD_B"
        elif cons_pass_rate >= 0.4: decision_b = "PASS_SOFT_B"
        else: decision_b = "FAIL_B"

    return {
        "ocr_conf": round(ocr_conf, 3), "digits": digits, "ops": ops, "eq_count": eq_count,
        "lines_total": lines_total, "parse_rate": round(parse_rate, 2),
        "cons_pass": round(cons_pass_rate, 2), "grid": round(grid_ratio, 3),
        "ink": round(ink_ratio, 3), "decision_a": decision_a, "decision_b": decision_b,
        "valid_list": valid_eq_list
    }

# (Phần main() tương tự bản cũ nhưng xuất JSON theo format mới của thầy)

import cv2
import numpy as np
import os
import json
import pytesseract
import re

# Cài đặt Tesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def recover_ink(img):
    """Kỹ thuật cứu ảnh lóa: Chia ảnh cho bản mờ của chính nó để triệt tiêu bóng gương"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    dilated = cv2.dilate(gray, np.ones((7,7), np.uint8))
    bg_img = cv2.medianBlur(dilated, 21)
    diff = cv2.absdiff(gray, bg_img)
    diff = cv2.bitwise_not(diff)
    norm = cv2.normalize(diff, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    return norm

def engine_v17_phoenix(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # 1. Cứu mực khỏi nền bẩn/lóa
    clean_gray = recover_ink(img)
    
    # 2. Nhị phân hóa kiểu "Bất chấp" (Dành cho Tesseract)
    # Dùng ngưỡng nhỏ (Window 11) để bắt nét chữ mảnh của IMG_011
    binary = cv2.adaptiveThreshold(clean_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                   cv2.THRESH_BINARY_INV, 11, 2)
    
    # 3. Xử lý Grid (Chỉ xóa đường dài vô tận)
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 40))
    grid = cv2.bitwise_or(cv2.morphologyEx(binary, cv2.MORPH_OPEN, h_kernel),
                          cv2.morphologyEx(binary, cv2.MORPH_OPEN, v_kernel))
    final_ink = cv2.subtract(binary, grid)
    
    # Đảo màu để OCR (Chữ đen nền trắng)
    ocr_input = cv2.bitwise_not(final_ink)
    
    # 4. OCR & KPI
    raw_text = pytesseract.image_to_string(ocr_input, config='--psm 6').strip()
    
    # Phân tích Logic Tầng B
    lines = [l.strip() for l in raw_text.split('\n') if '=' in l]
    eq_found = []
    cons_pass = 0
    
    for line in lines:
        try:
            # Sửa lỗi phổ biến
            clean = line.replace('S','5').replace('G','6').replace('l','1').replace('Z','2').replace('x','*')
            parts = clean.split('=')
            lhs_s = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0])
            rhs_s = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1])
            if eval(lhs_s) == eval(rhs_s):
                cons_pass += 1
                eq_found.append(f"{lhs_s}={rhs_s}")
        except: pass

    # Tính toán chỉ số
    digits = sum(c.isdigit() for c in raw_text)
    ops = sum(1 for c in raw_text if c in '+-*/=')
    parse_rate = len(eq_found) / len(raw_text.split('\n')) if len(raw_text.split('\n')) > 0 else 0
    
    # DoD-A Routing
    decision_a = "FAIL_A"
    if digits >= 8 and ops >= 2 and len(eq_found) >= 1: decision_a = "PASS_SOFT_A"
    
    # DoD-B Grading
    decision_b = "SKIP_B"
    if "PASS" in decision_a:
        decision_b = "PASS_SOFT_B" if cons_pass > 0 else "FAIL_B"

    return {
        "file": os.path.basename(img_path),
        "digits": digits, "ops": ops, "eq": len(eq_found),
        "cons_pass": cons_pass, "parse_rate": round(parse_rate, 2),
        "decision_a": decision_a, "decision_b": decision_b, "text": raw_text[:50]
    }

def main():
    print(f"{'FILE':<15} | {'DIG':<4} | {'EQ':<3} | {'CONS':<4} | {'DoD-A':<12} | {'DoD-B':<12}")
    print("-" * 70)
    for i in range(1, 17):
        fname = f"IMG_{i:03d}.jpg"
        res = engine_v17_phoenix(os.path.join(r"D:\V10_SYSTEM\sample_images", fname))
        if res:
            print(f"{res['file']:<15} | {res['digits']:<4} | {res['eq']:<3} | {res['cons_pass']:<4} | {res['decision_a']:<12} | {res['decision_b']:<12}")

if __name__ == "__main__":
    main()

import cv2
import numpy as np
import os
import json
import pytesseract
import re

# Cấu hình Tesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def check_logic_strict(line):
    line = line.replace('x', '*').replace(':', '/').strip()
    if '=' not in line: return None
    try:
        # Bóc tách hai vế
        parts = line.split('=')
        lhs_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0])
        rhs_str = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1])
        if not lhs_str or not rhs_str: return None
        
        lhs_val = eval(lhs_str)
        rhs_val = eval(rhs_str)
        
        if abs(lhs_val - rhs_val) < 1e-5:
            return f"{lhs_val} == {rhs_val} (True)"
    except: pass
    return None

def engine_v9_lasso(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # 1. Tách lớp Mực bằng Max-Contrast (ADN KMD)
    gray = np.min(img, axis=2)
    
    # 2. Tạo mặt nạ Lasso bao quanh đối tượng (Ý tưởng của Thầy)
    # Dùng Blackhat để nổi bật nét chữ và lưới
    kernel_top = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    blackhat = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, kernel_top)
    _, mask_ink = cv2.threshold(blackhat, 10, 255, cv2.THRESH_BINARY)
    
    # Dùng Dilate để tạo vùng Lasso bao quanh cụm chữ
    lasso_kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    lasso_mask = cv2.dilate(mask_ink, lasso_kernel, iterations=2)
    
    # 3. Grid Kill L2 (ADN KMD v7 / Grok) chỉ trong vùng Lasso
    # Tính toán hình chiếu để tìm Grid
    h_proj = np.sum(mask_ink, axis=1)
    v_proj = np.sum(mask_ink, axis=0)
    
    # Triệt tiêu grid nếu nó nằm trong vùng Lasso
    clean_gray = gray.copy()
    h_lines = np.where(h_proj > np.mean(h_proj) + 1.2 * np.std(h_proj))[0]
    v_lines = np.where(v_proj > np.mean(v_proj) + 1.2 * np.std(v_proj))[0]
    
    for l in h_lines: clean_gray[l, :] = 255
    for l in v_lines: clean_gray[:, l] = 255
    
    # Phục hồi: Chỉ áp dụng việc xóa grid tại những nơi Lasso cho phép
    final_img = np.where(lasso_mask > 0, clean_gray, 255)

    # 4. OCR & Kiểm định
    final_bin = cv2.adaptiveThreshold(final_img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 21, 11)
    
    # Lấy dữ liệu OCR Conf
    data = pytesseract.image_to_data(final_bin, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(confs) / 100 if confs else 0
    
    ocr_raw = pytesseract.image_to_string(final_bin, config='--psm 6').strip()
    
    # Phân tích logic
    valid_eqs = []
    for line in ocr_raw.split('\n'):
        logic = check_logic_strict(line)
        if logic: valid_eqs.append({line.strip(): logic})
            
    digits = sum(c.isdigit() for c in ocr_raw)
    ops = sum(1 for c in ocr_raw if c in '+-*/=')
    
    # Đánh giá theo DoD của Thầy
    status = "FAIL"
    if avg_conf >= 0.22 and digits >= 8 and ops >= 3 and len(valid_eqs) >= 3:
        status = "PASS_HARD"
    elif avg_conf >= 0.12 and digits >= 8 and ops >= 3 and len(valid_eqs) >= 1:
        status = "PASS_SOFT"
        
    return status, avg_conf, digits, ops, len(valid_eqs), valid_eqs, final_bin

def main():
    IN_DIR = r"D:\V10_SYSTEM\sample_images"
    OUT_DIR = r"D:\V10_SYSTEM\PHASE01_V6_1\output"
    if not os.path.exists(OUT_DIR): os.makedirs(OUT_DIR)
    
    report = []
    print("\n" + "="*50 + "\nKMD V9: LASSO HYBRID SYSTEM ACTIVATED\n" + "="*50)
    
    for i in range(1, 17):
        fname = f"IMG_{i:03d}.jpg"
        pth = os.path.join(IN_DIR, fname)
        if not os.path.exists(pth): continue
        
        st, conf, d, o, eq_c, v_list, out_img = engine_v9_lasso(pth)
        cv2.imwrite(os.path.join(OUT_DIR, f"LASSO_V9_{fname}"), out_img)
        
        report.append({
            "file": fname, "status": st, "ocr_conf": round(conf, 3),
            "digits": d, "ops": o, "valid_equations": eq_c, "LHS_vs_RHS": v_list
        })
        print(f"[*] {fname}: {st} | Logic OK: {eq_c}")

    with open(os.path.join(OUT_DIR, 'summary_Gemini_V9_Lasso.json'), 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    print("\nHOÀN TẤT. KIỂM TRA FILE: summary_Gemini_V9_Lasso.json")

if __name__ == "__main__":
    main()

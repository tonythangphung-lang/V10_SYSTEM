import cv2
import numpy as np
import os
import json
import pytesseract
import re

# Cấu hình Tesseract (Thầy sửa đường dẫn nếu cần)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def clean_ocr_error(text):
    # Sửa các lỗi OCR phổ biến trong toán học
    text = text.replace('l', '1').replace('I', '1').replace('O', '0').replace('o', '0')
    text = text.replace('?', '7').replace('Z', '2').replace('S', '5').replace('G', '6')
    text = text.replace('x', '*').replace(':', '/').replace(' ', '')
    return text

def check_logic_pro(text):
    valid_eqs = []
    lines = text.split('\n')
    for line in lines:
        if '=' not in line: continue
        
        # Tiền xử lý dòng text
        clean_line = clean_ocr_error(line)
        
        try:
            parts = clean_line.split('=')
            if len(parts) != 2: continue
            
            # Bóc tách vế trái và phải
            lhs_raw = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0])
            rhs_raw = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1])
            
            if not lhs_raw or not rhs_raw: continue
            
            # Tính toán
            lhs_val = eval(lhs_raw)
            rhs_val = eval(rhs_raw)
            
            # So sánh (Chấp nhận sai số nhỏ)
            if abs(lhs_val - rhs_val) < 1e-5:
                # Lưu lại phương trình gốc để dễ đọc
                valid_eqs.append(f"{line.strip()} [OK]")
        except:
            pass
    return valid_eqs

def engine_v12_pro(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # 1. Tách Mực (Giữ mực đậm nhất)
    gray = np.min(img, axis=2)
    
    # Nghịch đảo để chữ và lưới thành màu trắng, nền đen
    binary = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 15, 5)

    # 2. BẮT LƯỚI BẰNG HÌNH THÁI HỌC (Morphology)
    # Tự động tính scale dựa trên kích thước ảnh
    scale_h = int(img.shape[1] / 30) # Chiều dài dòng kẻ ngang tối thiểu
    scale_v = int(img.shape[0] / 30) # Chiều dài dòng kẻ dọc tối thiểu

    # Kernel ngang và dọc
    kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (scale_h, 1))
    kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, scale_v))

    # Lọc lấy lưới (Open operation: Erode -> Dilate)
    # Chỉ giữ lại cấu trúc khớp với kernel
    grid_h = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel_h)
    grid_v = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel_v)
    
    # Gộp lưới
    grid_mask = cv2.add(grid_h, grid_v)
    
    # Dãn nở lưới một chút để bao trùm các pixel rìa
    kernel_dilate = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    grid_mask = cv2.dilate(grid_mask, kernel_dilate, iterations=1)

    # 3. LOẠI BỎ LƯỚI & INPAINTING (Tái tạo vùng bị mất)
    # Inpaint: Dùng thuật toán Telea để lấp đầy vùng grid_mask dựa trên pixel lân cận
    # Bước này giúp hàn gắn các nét chữ bị lưới cắt ngang
    img_clean = cv2.inpaint(img, grid_mask, 3, cv2.INPAINT_TELEA)
    
    # Chuyển về Gray và xử lý lại để OCR
    gray_clean = cv2.cvtColor(img_clean, cv2.COLOR_BGR2GRAY)
    
    # Tăng độ tương phản (CLAHE)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    gray_clean = clahe.apply(gray_clean)
    
    # Nhị phân hóa cuối cùng
    final_bin = cv2.adaptiveThreshold(gray_clean, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)

    # 4. OCR & KPI
    data = pytesseract.image_to_data(final_bin, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(confs)/100 if confs else 0
    
    # Thử PSM 6 (Block) trước, nếu ít số quá thử PSM 11 (Sparse)
    ocr_text = pytesseract.image_to_string(final_bin, config='--psm 6').strip()
    digits = sum(c.isdigit() for c in ocr_text)
    
    if digits < 5:
        ocr_text = pytesseract.image_to_string(final_bin, config='--psm 11').strip()
        digits = sum(c.isdigit() for c in ocr_text)

    valid_eqs = check_logic_pro(ocr_text)
    ops = sum(1 for c in ocr_text if c in '+-*/=')
    
    # Decision (DoD của Thầy)
    status = "FAIL"
    if avg_conf >= 0.22 and digits >= 8 and ops >= 3 and len(valid_eqs) >= 3:
        status = "PASS_HARD"
    elif avg_conf >= 0.12 and digits >= 8 and ops >= 3 and len(valid_eqs) >= 1:
        status = "PASS_SOFT"
    
    return {
        "status": status,
        "ocr_conf": round(avg_conf, 3),
        "digits": digits,
        "ops": ops,
        "valid_equations": len(valid_eqs),
        "LHS_vs_RHS": valid_eqs
    }, final_bin

def main():
    IN_DIR = r"D:\V10_SYSTEM\sample_images"
    OUT_DIR = r"D:\V10_SYSTEM\PHASE01_V6_1\output"
    if not os.path.exists(OUT_DIR): os.makedirs(OUT_DIR)
    
    report = []
    print("\n" + "="*60 + "\nKMD V12: PRO MODE - MORPHOLOGICAL RECONSTRUCTION\n" + "="*60)
    
    for i in range(1, 17):
        fname = f"IMG_{i:03d}.jpg"
        path = os.path.join(IN_DIR, fname)
        if not os.path.exists(path): continue
        
        # Chạy Engine V12
        res, img_out = engine_v12_pro(path)
        
        # Lưu ảnh kết quả
        cv2.imwrite(os.path.join(OUT_DIR, f"PRO_V12_{fname}"), img_out)
        
        # Thêm vào report
        res["file"] = fname
        report.append(res)
        
        # In Log chi tiết ra màn hình
        print(f"[*] {fname} -> {res['status']}")
        print(f"    Conf: {res['ocr_conf']} | Digits: {res['digits']} | Eqs: {res['valid_equations']}")
        if res['LHS_vs_RHS']:
            print(f"    Logic: {res['LHS_vs_RHS'][0]} ...") # In thử 1 dòng logic
        print("-" * 40)

    # Xuất JSON
    json_path = os.path.join(OUT_DIR, 'summary_Gemini_V12_Pro.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    print(f"\n[DONE] Report saved to: {json_path}")

if __name__ == "__main__":
    main()

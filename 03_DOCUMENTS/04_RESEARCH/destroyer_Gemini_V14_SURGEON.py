import cv2
import numpy as np
import os
import json
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def check_logic_pro(text):
    valid_eqs = []
    # Từ điển cứu hộ OCR chuyên sâu cho toán học
    text = text.replace('l', '1').replace('I', '1').replace('Z', '2').replace('S', '5')
    text = text.replace('O', '0').replace('o', '0').replace('G', '6').replace('B', '8')
    lines = text.split('\n')
    for line in lines:
        if '=' not in line: continue
        try:
            line = line.replace('x', '*').replace(':', '/')
            parts = line.split('=')
            lhs = eval(re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[0]))
            rhs = eval(re.sub(r'[^\d\+\-\*\/\(\)\.]', '', parts[1]))
            if abs(lhs - rhs) < 1e-5: valid_eqs.append(f"{lhs}={rhs}")
        except: pass
    return valid_eqs

def engine_v14_surgeon(img_path):
    img = cv2.imread(img_path)
    if img is None: return None
    
    # 1. PHẪU THUẬT ÁNH SÁNG (Dành riêng cho IMG_015, 016)
    # Chuyển sang Lab để cân bằng độ sáng mà không mất màu mực
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2Lab)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    cl = clahe.apply(l)
    img_balanced = cv2.merge((cl, a, b))
    img_balanced = cv2.cvtColor(img_balanced, cv2.COLOR_Lab2BGR)
    
    # 2. TÁCH MỰC ĐA KÊNH (Multi-channel extraction)
    # Lấy min của 3 kênh để bắt mực đậm, sau đó dùng Top-hat để nổi bật chữ
    gray = np.min(img_balanced, axis=2)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    blackhat = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, kernel)
    
    # 3. KHỬ LƯỚI BẰNG SNIPER L2 (Cải tiến từ Grok)
    # Dùng nhị phân hóa cục bộ trên Blackhat
    thresh = cv2.threshold(blackhat, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    
    # Loại bỏ các thành phần có hình dáng "quá dài" (là lưới)
    cnts, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        if w > 5*h or h > 5*w: # Nếu là đường kẻ dài
            cv2.drawContours(thresh, [c], -1, 0, -1)

    # 4. HÀN GẮN NÉT CHỮ (Morphological Closing)
    final_bin = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, np.ones((2,2), np.uint8))
    
    # 5. OCR DÒNG CHẢY (Stream OCR)
    # Đảo màu về chuẩn Tesseract (Chữ đen nền trắng)
    final_for_ocr = cv2.bitwise_not(final_bin)
    
    # Phóng to ảnh để cứu các số nhỏ trong IMG_013, 014
    final_for_ocr = cv2.resize(final_for_ocr, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # OCR với chế độ nhận diện dòng đơn (PSM 6)
    ocr_raw = pytesseract.image_to_string(final_for_ocr, config='--psm 6')
    
    # Phân tích logic và KPI
    valid_eqs = check_logic_pro(ocr_raw)
    data = pytesseract.image_to_data(final_for_ocr, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in data['conf'] if c != '-1']
    avg_conf = np.mean(confs)/100 if confs else 0
    
    digits = sum(c.isdigit() for c in ocr_raw)
    ops = sum(1 for c in ocr_raw if c in '+-*/=')
    
    status = "FAIL"
    if avg_conf >= 0.22 and digits >= 8 and len(valid_eqs) >= 3: status = "PASS_HARD"
    elif avg_conf >= 0.12 and digits >= 8 and len(valid_eqs) >= 1: status = "PASS_SOFT"
    
    return status, avg_conf, digits, ops, len(valid_eqs), valid_eqs, final_for_ocr

def main():
    in_dir = r"D:\V10_SYSTEM\sample_images"
    out_dir = r"D:\V10_SYSTEM\PHASE01_V6_1\output"
    if not os.path.exists(out_dir): os.makedirs(out_dir)
    
    results = []
    print("\n" + "="*60 + "\nKMD V14: THE SURGEON - FINAL BATTLE (11-16)\n" + "="*60)
    
    for i in range(11, 17): # Tập trung bắn tỉa 6 ảnh cuối
        fname = f"IMG_{i:03d}.jpg"
        path = os.path.join(in_dir, fname)
        if not os.path.exists(path): continue
        
        st, conf, d, o, n_eq, v_list, out_img = engine_v14_surgeon(path)
        cv2.imwrite(os.path.join(out_dir, f"SURGEON_V14_{fname}"), out_img)
        
        results.append({"file": fname, "status": st, "eq": n_eq, "logic": v_list})
        print(f"[*] {fname} | Status: {st} | Logic OK: {n_eq}")
        if v_list: print(f"    -> {v_list[0]}")

    with open(os.path.join(out_dir, 'summary_Gemini_V14.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    main()

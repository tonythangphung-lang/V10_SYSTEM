import os
import json
import cv2
import numpy as np
import re

try:
    import pytesseract
except ImportError:
    pytesseract = None
    print("CẢNH BÁO: Chưa cài pytesseract → OCR=0")

# ================== PREPROCESS OCR MẠNH ==================
def preprocess_for_ocr(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(8,8))
    enhanced = clahe.apply(gray)
    _, bin = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    bin = cv2.dilate(bin, np.ones((2,2), np.uint8), iterations=1)
    bin = cv2.erode(bin, np.ones((2,2), np.uint8), iterations=1)
    return bin

# ================== GRID REMOVAL ==================
def remove_grid_enhanced(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    enhanced = cv2.merge((l, a, b))
    enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
    
    hsv = cv2.cvtColor(enhanced, cv2.COLOR_BGR2HSV)
    lower_grid = np.array([70, 25, 70])
    upper_grid = np.array([140, 150, 230])
    mask = cv2.inRange(hsv, lower_grid, upper_grid)
    kernel = np.ones((3,3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=3)
    mask = cv2.dilate(mask, kernel, iterations=2)
    
    nogrid = cv2.inpaint(enhanced, mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
    return nogrid

# ================== PARSER SIÊU LINH HOẠT ==================
def super_flexible_parse(text):
    text = re.sub(r'\s+', ' ', text.strip())
    text = text.replace('x', '×').replace('X', '×').replace('*', '×').replace(':', '÷')
    
    # Tìm pattern cơ bản nhất
    match = re.search(r'(-?\d+(?:\.\d+)?)\s*([+\-×÷])\s*(-?\d+(?:\.\d+)?)\s*=\s*(-?\d+(?:\.\d+)?)', text)
    if match:
        a, op, b, c = match.groups()
        lhs = manual_calculate(a, op, b)
        if lhs is not None:
            try:
                rhs = float(c)
                return lhs, rhs, text, True
            except:
                pass
    
    # Fallback split =
    if '=' in text:
        parts = text.split('=', 1)
        if len(parts) == 2:
            lhs_text = parts[0].strip()
            rhs_text = parts[1].strip()
            try:
                rhs = float(rhs_text)
            except:
                return None, None, text, False
            # Thử parse LHS đơn giản
            lhs_match = re.search(r'(-?\d+(?:\.\d+)?)\s*([+\-×÷])\s*(-?\d+(?:\.\d+)?)', lhs_text)
            if lhs_match:
                a, op, b = lhs_match.groups()
                lhs = manual_calculate(a, op, b)
                if lhs is not None:
                    return lhs, rhs, text, True
    return None, None, text, False

def manual_calculate(a, op, b):
    try:
        a, b = float(a), float(b)
        if op == '+': return a + b
        if op == '-': return a - b
        if op in ['×', '*']: return a * b
        if op in ['÷', '/']: return a / b if b != 0 else None
    except:
        return None
    return None

# ================== MAIN RUN ==================
input_dir = r'D:\V10_SYSTEM\sample_images'
output_dir = r'D:\V10_SYSTEM\PHASE01_V6_1\output\DMK_grok_KAITO_V8'
os.makedirs(output_dir, exist_ok=True)

results = {}

print("\n=== BẮT ĐẦU V8 — PREPROCESS OCR MẠNH + PARSER SIÊU LỎNG ===")
for i in range(1, 17):
    img_path = os.path.join(input_dir, f'IMG_{i:03d}.jpg')
    if not os.path.exists(img_path):
        continue
    img = cv2.imread(img_path)
    key = f'IMG_{i:03d}'
    print(f'\n--- {key} ---')
    
    processed = remove_grid_enhanced(img)
    ocr_ready = preprocess_for_ocr(processed)
    cv2.imwrite(os.path.join(output_dir, f'{key}_ocr_ready.jpg'), ocr_ready)
    
    custom_config = r'--oem 3 --psm 6'
    full_text = pytesseract.image_to_string(ocr_ready, config=custom_config).strip()
    full_text = re.sub(r'\s+', ' ', full_text)
    digits = len(re.findall(r'\d', full_text))
    ops = len(re.findall(r'[\+\-\×\÷\*\=]', full_text))
    eq_count = full_text.count('=')
    
    # Tính conf approximate từ full text (nếu boxes fail)
    ocr_conf = 0.0  # fallback nếu boxes fail
    try:
        boxes = pytesseract.image_to_boxes(ocr_ready, config=custom_config)
        confs = []
        for line in boxes.splitlines():
            parts = line.split()
            if len(parts) == 6:
                conf = int(parts[5])
                if conf > 10:
                    confs.append(conf)
        ocr_conf = np.mean(confs)/100 if confs else 0.0
    except:
        print("Boxes fail → conf fallback 0.0")
    
    # Manual line split
    lines_text = full_text.split('\n')
    lines_text = [l.strip() for l in lines_text if l.strip()]
    lines_total = len(lines_text)
    line_texts = []
    valid_equations = []
    for text in lines_text:
        if len(re.findall(r'\d', text)) >= 2 or '=' in text or re.search(r'[+\-×÷]', text):
            line_texts.append(text)
            lhs, rhs, raw, parsed = super_flexible_parse(text)
            if parsed:
                pass_check = abs(lhs - rhs) < 1.0 if lhs is not None else False
                eq = {'raw': raw, 'lhs': lhs, 'rhs': rhs, 'pass': pass_check}
                valid_equations.append(eq)
    
    lines_used = len(line_texts)
    valid_eq = len(valid_equations)
    parse_rate = valid_eq / lines_used if lines_used > 0 else 0.0
    cons_pass_rate = sum(e['pass'] for e in valid_equations) / valid_eq if valid_eq > 0 else 0.0
    cons_fail_critical = valid_eq - sum(e['pass'] for e in valid_equations)
    
    # Grid ratio
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 15, 3)
    proj = np.sum(thresh, axis=1)
    threshold = np.mean(proj) + np.std(proj)
    peaks = np.where(proj > threshold)[0]
    if len(peaks) > 0:
        peaks = peaks[np.insert(np.diff(peaks) > 10, 0, True)]
    peaks_count = len(peaks)
    grid_ratio = min(1.0, peaks_count / 50.0)
    ink_ratio = round(np.mean(img < 180) / 3.0, 3)
    
    # Decision
    pass_soft_a = (ocr_conf >= 0.12 and digits >= 8 and ops >= 3 and eq_count >= 1)
    pass_hard_a = (ocr_conf >= 0.22 and digits >= 8 and ops >= 3 and eq_count >= 2)
    decision_a = 'PASS_HARD_A' if pass_hard_a else 'PASS_SOFT_A' if pass_soft_a else 'FAIL_A'
    
    reasons = []
    if grid_ratio > 0.7: reasons.append('DENSE_SUSPECT')
    if ocr_conf < 0.12: reasons.append('CONF_LOW')
    if digits < 8: reasons.append('DIGITS_TOO_FEW')
    if ops < 3: reasons.append('OPS_TOO_FEW')
    if eq_count < 1: reasons.append('EQ_TOO_FEW')
    
    if decision_a == 'FAIL_A':
        decision_b = 'SKIP_B'
    else:
        if valid_eq == 0: reasons.append('PARSE_ZERO')
        if parse_rate < 0.30: reasons.append('PARSE_RATE_LOW')
        if cons_pass_rate < 0.60: reasons.append('CONSISTENCY_LOW')
        if cons_fail_critical > 0: reasons.append('CRITICAL_FAIL')
        
        pass_soft_b = pass_soft_a and valid_eq >= 1 and parse_rate >= 0.30 and cons_pass_rate >= 0.60
        pass_hard_b = pass_hard_a and valid_eq >= 3 and parse_rate >= 0.50 and cons_pass_rate >= 0.80 and cons_fail_critical == 0
        decision_b = 'PASS_HARD_B' if pass_hard_b else 'PASS_SOFT_B' if pass_soft_b else 'FAIL_B'
    
    print(f"ocr_conf: {ocr_conf:.3f} | digits: {digits} | ops: {ops} | eq_count: {eq_count}")
    print(f"lines_total: {lines_total} | lines_used: {lines_used} | valid_eq: {valid_eq}")
    print(f"parse_rate: {parse_rate:.2f} | cons_pass: {cons_pass_rate:.2f} | critical_fail: {cons_fail_critical}")
    print(f"grid_ratio: {round(grid_ratio, 3)} | decision_A: {decision_a} | decision_B: {decision_b} | reasons: {', '.join(reasons) if reasons else '-'}")
    
    results[key] = {
        'ocr_conf': round(ocr_conf, 3),
        'digits': digits,
        'ops': ops,
        'eq_count': eq_count,
        'lines_total': lines_total,
        'lines_used': lines_used,
        'valid_eq': valid_eq,
        'parse_rate': round(parse_rate, 2),
        'cons_pass': round(cons_pass_rate, 2),
        'cons_fail_critical': cons_fail_critical,
        'grid_ratio': round(grid_ratio, 3),
        'ink_ratio': ink_ratio,
        'decision_A': decision_a,
        'decision_B': decision_b,
        'reasons': ', '.join(reasons) if reasons else '-'
    }

json_path = os.path.join(output_dir, 'DMK_grok_KAITO_V8_results.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print('\n=== HOÀN TẤT V8 — PREPROCESS MẠNH ===')
print(f'Kết quả: {json_path}')
print('Paste json lại cho con ngay!')

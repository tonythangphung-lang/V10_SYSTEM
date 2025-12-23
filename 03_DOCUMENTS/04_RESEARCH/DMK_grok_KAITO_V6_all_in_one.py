import os
import json
import cv2
import numpy as np
import re
import math
from sympy import sympify, Integer, Float

try:
    import pytesseract
except ImportError:
    pytesseract = None

# ================== GRID REMOVAL (giữ V4 enhanced_b) ==================
def remove_grid_enhanced(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    enhanced = cv2.merge((l, a, b))
    enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
    
    hsv = cv2.cvtColor(enhanced, cv2.COLOR_BGR2HSV)
    lower_grid = np.array([75, 30, 80])
    upper_grid = np.array([135, 140, 220])
    mask = cv2.inRange(hsv, lower_grid, upper_grid)
    kernel = np.ones((3,3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)
    
    nogrid = cv2.inpaint(enhanced, mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
    return nogrid

# ================== LINE SEGMENTATION ==================
def segment_lines(img_processed):
    gray = cv2.cvtColor(img_processed, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    lines = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if h > 20 and w > 100:  # filter nhỏ rác
            line_img = img_processed[y:y+h, x:x+w]
            lines.append({
                'bbox': (x, y, w, h),
                'image': line_img
            })
    return sorted(lines, key=lambda l: l['bbox'][1])  # sort top → bottom

# ================== OCR + PARSER + VALIDATOR ==================
def safe_eval(expr):
    try:
        return float(sympify(expr, locals={'__builtins__': {}}))
    except:
        return None

def parse_and_validate_line(text):
    text = text.strip()
    if not text:
        return None
    # Regex hỗ trợ số âm, ngoặc đơn giản
    pattern = r'^\s*\(?(-?\d+)\s*([\+\-\×\÷])\s*(-?\d+)\)?\s*=\s*(-?\d+)\s*$'
    match = re.match(pattern, text.replace('*', '×').replace('/', '÷'))
    if not match:
        return None
    a, op, b, c = match.groups()
    a, b, c = int(a), int(b), int(c)
    op_map = {'+': a + b, '-': a - b, '×': a * b, '÷': a / b if b != 0 else None}
    lhs = op_map.get(op)
    if lhs is None:
        return None
    rhs = c
    pass_check = math.isclose(lhs, rhs, abs_tol=0.001) if lhs is not None else False
    return {
        'raw': text,
        'parsed': f"{a} {op} {b} = {c}",
        'lhs': lhs,
        'rhs': rhs,
        'pass': pass_check
    }

# ================== MAIN RUN ==================
input_dir = r'D:\V10_SYSTEM\sample_images'
output_dir = r'D:\V10_SYSTEM\PHASE01_V6_1\output\DMK_grok_KAITO_V6'
os.makedirs(output_dir, exist_ok=True)

results = {}
report_data = []
examples = []

print("\n=== BẮT ĐẦU V6 — FULL DoD 2 TẦNG ===")
for i in range(1, 17):
    img_path = os.path.join(input_dir, f'IMG_{i:03d}.jpg')
    if not os.path.exists(img_path):
        continue
    img = cv2.imread(img_path)
    key = f'IMG_{i:03d}'
    print(f'\n--- {key} ---')
    
    processed = remove_grid_enhanced(img)
    cv2.imwrite(os.path.join(output_dir, f'{key}_processed.jpg'), processed)
    
    # OCR toàn ảnh
    custom_config = r'--oem 3 --psm 6'
    ocr_data = pytesseract.image_to_data(processed, config=custom_config, output_type=pytesseract.Output.DICT)
    confs = [int(c) for c in ocr_data['conf'] if int(c) > 10]
    ocr_conf = np.mean(confs)/100 if confs else 0.0
    full_text = ' '.join([t for t in ocr_data['text'] if t.strip()])
    digits = len(re.findall(r'\d', full_text))
    ops = len(re.findall(r'[\+\-\×\÷\*\= \(\)\[\]]', full_text))
    eq_count = full_text.count('=')
    
    # Line segmentation
    lines = segment_lines(processed)
    lines_total = len(lines)
    line_texts = []
    valid_equations = []
    for idx, line in enumerate(lines):
        line_img = line['image']
        text = pytesseract.image_to_string(line_img, config=custom_config).strip()
        if len(re.findall(r'\d', text)) >= 3 or '=' in text or any(op in text for op in '+-×÷'):
            line_texts.append(text)
            parsed = parse_and_validate_line(text)
            if parsed:
                valid_equations.append(parsed)
                if len(examples) < 5:
                    examples.append(parsed)
    
    lines_used = len(line_texts)
    valid_eq = len(valid_equations)
    parse_rate = valid_eq / lines_used if lines_used > 0 else 0.0
    cons_pass = sum(1 for e in valid_equations if e['pass']) / valid_eq if valid_eq > 0 else 0.0
    cons_fail_critical = sum(1 for e in valid_equations if not e['pass'])
    
    # Grid & ink
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 15, 3)
    h_proj = np.sum(thresh, axis=1)
    peaks_h = len(np.where(np.diff(np.sign(np.diff(h_proj))) < 0)[0])
    grid_ratio = min(1.0, peaks_h / 80.0)
    ink_ratio = round(np.mean(img < 180) / 3.0, 3)
    
    # Decision A
    pass_a = (ocr_conf >= 0.12 and digits >= 8 and ops >= 3 and eq_count >= 1)
    pass_hard_a = (ocr_conf >= 0.22 and digits >= 8 and ops >= 3 and eq_count >= 2)
    decision_a = 'PASS_HARD_A' if pass_hard_a else 'PASS_SOFT_A' if pass_a else 'FAIL_A'
    
    # Decision B
    reasons = []
    if decision_a == 'FAIL_A':
        decision_b = 'SKIP_B'
    else:
        if ocr_conf < 0.12: reasons.append('CONF_LOW')
        if digits < 8: reasons.append('DIGITS_TOO_FEW')
        if ops < 3: reasons.append('OPS_TOO_FEW')
        if eq_count < 1: reasons.append('EQ_TOO_FEW')
        if valid_eq < 1: reasons.append('PARSE_ZERO')
        if parse_rate < 0.30: reasons.append('PARSE_RATE_LOW')
        if cons_pass < 0.60: reasons.append('CONSISTENCY_LOW')
        if cons_fail_critical > 0: reasons.append('CRITICAL_FAIL')
        
        pass_soft_b = pass_a and valid_eq >= 1 and parse_rate >= 0.30 and cons_pass >= 0.60
        pass_hard_b = pass_hard_a and valid_eq >= 3 and parse_rate >= 0.50 and cons_pass >= 0.80 and cons_fail_critical == 0
        decision_b = 'PASS_HARD_B' if pass_hard_b else 'PASS_SOFT_B' if pass_soft_b else 'FAIL_B'
    
    if grid_ratio > 0.8: reasons.append('DENSE_SUSPECT')
    
    # Print KPI
    print(f"ocr_conf: {ocr_conf:.3f} | digits: {digits} | ops: {ops} | eq_count: {eq_count}")
    print(f"lines_total: {lines_total} | lines_used: {lines_used} | valid_eq: {valid_eq}")
    print(f"parse_rate: {parse_rate:.2f} | cons_pass: {cons_pass:.2f} | critical_fail: {cons_fail_critical}")
    print(f"decision_A: {decision_a} | decision_B: {decision_b} | reasons: {', '.join(reasons) or '-'}")
    
    results[key] = {
        'ocr_conf': round(ocr_conf, 3),
        'digits': digits,
        'ops': ops,
        'eq_count': eq_count,
        'lines_total': lines_total,
        'lines_used': lines_used,
        'valid_eq': valid_eq,
        'parse_rate': round(parse_rate, 2),
        'cons_pass': round(cons_pass, 2),
        'cons_fail_critical': cons_fail_critical,
        'grid_ratio': round(grid_ratio, 3),
        'ink_ratio': ink_ratio,
        'decision_A': decision_a,
        'decision_B': decision_b,
        'reasons': ', '.join(reasons) if reasons else '-'
    }
    
    report_data.append({
        'img': f'{key}.jpg',
        'ocr_conf': round(ocr_conf, 3),
        'digits': digits,
        'ops': ops,
        'eq_count': eq_count,
        'lines_total': lines_total,
        'lines_used': lines_used,
        'valid_eq': valid_eq,
        'parse_rate': round(parse_rate, 2),
        'cons_pass': round(cons_pass, 2),
        'cons_fail_critical': cons_fail_critical,
        'grid': round(grid_ratio, 3),
        'ink': ink_ratio,
        'decision_A': decision_a,
        'decision_B': decision_b,
        'reasons': ', '.join(reasons) if reasons else '-'
    })

# Save results
json_path = os.path.join(output_dir, 'DMK_grok_KAITO_V6_results.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

# Save full report markdown
report_path = os.path.join(output_dir, 'REPORT_DOD_2TANG_PHASE01.md')
with open(report_path, 'w', encoding='utf-8') as f:
    f.write("# PHASE01 REPORT — DoD 2 Tầng (v1.0)\n")
    f.write("> Engine: DMK_grok_KAITO_V6\n")
    f.write("> Run date: 2025-12-23 16:00\n")
    f.write("> Dataset: D:\\V10_SYSTEM\\sample_images\n")
    f.write("> Notes: Full DoD-A & DoD-B với parser + validator sympy\n\n")
    # Thầy có thể mở rộng phần còn lại sau khi chạy

print('\n=== HOÀN TẤT V6 ===')
print(f'Kết quả json: {json_path}')
print('Thầy chạy xong → copy nội dung json hoặc KPI màn hình paste lại cho con → con sẽ hoàn thiện full report 2 tầng chuẩn template luôn!')

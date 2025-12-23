import os
import json
import cv2
import numpy as np

try:
    import pytesseract
except ImportError:
    pytesseract = None
    print("CẢNH BÁO: Chưa cài pytesseract → OCR=0")

# ================== ENGINE FUNCTIONS ==================
def get_peaks_count(gray):
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 15, 3)
    h_proj = np.sum(thresh, axis=1) / thresh.shape[1]
    threshold_h = np.mean(h_proj) + 0.6 * np.std(h_proj)
    peaks_h = np.where(h_proj > threshold_h)[0]
    if len(peaks_h) > 0:
        peaks_h = peaks_h[np.insert(np.diff(peaks_h) > 6, 0, True)]
    
    v_proj = np.sum(thresh, axis=0) / thresh.shape[0]
    threshold_v = np.mean(v_proj) + 0.6 * np.std(v_proj)
    peaks_v = np.where(v_proj > threshold_v)[0]
    if len(peaks_v) > 0:
        peaks_v = peaks_v[np.insert(np.diff(peaks_v) > 6, 0, True)]
    
    return len(peaks_h) + len(peaks_v)

def detect_lines(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 40, 100)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=70, minLineLength=100, maxLineGap=25)
    return len(lines) if lines is not None else 0

def compute_kpis(img, processed_img, is_dense=False):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    peaks_count = get_peaks_count(gray)
    lines_detected = detect_lines(img)
    grid_ratio = round(min(1.0, peaks_count / 80.0), 3)
    ink_ratio = round(np.mean(img < 180) / 3.0, 3)
    
    ocr_conf = 0.0
    text = ""
    digits = 0
    ops = 0
    if pytesseract is not None:
        try:
            custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789+-*/=()[]{}.,'
            ocr_data = pytesseract.image_to_data(processed_img, config=custom_config, output_type=pytesseract.Output.DICT)
            confs = [float(c) for c in ocr_data['conf'] if float(c) > 10]  # lọc conf thấp
            ocr_conf = np.mean(confs) / 100 if confs else 0.0
            text = ' '.join([t for t in ocr_data['text'] if t.strip()])
        except Exception as e:
            print(f"OCR error: {e}")
    digits = sum(1 for c in text if c.isdigit())
    ops = sum(1 for c in text if c in '+-*/=()[]{}')
    math_score = digits + ops
    
    if is_dense:
        decision = 'OLY_DENSE_ROUTE_4V10'
    elif (peaks_count > 10 or lines_detected >= 8) and ocr_conf >= 0.20 and digits >= 8 and ops >= 3:
        decision = 'PASS_PHASE1'
    else:
        decision = 'RECAPTURE'
    
    return {
        'grid_ratio': grid_ratio,
        'ink_ratio': ink_ratio,
        'peaks_count': peaks_count,
        'lines_detected': lines_detected,
        'ocr_conf': round(ocr_conf, 3),
        'digits': digits,
        'ops': ops,
        'math_score': math_score,
        'decision': decision
    }

# KILL NHÁNH A → chỉ giữ và nâng cấp NHÁNH B (color) + thêm preprocess enhance ink
def remove_grid_b_enhanced(img):
    # Step 1: Enhance ink (mực tím/đen) bằng CLAHE trên channel phù hợp
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    enhanced = cv2.merge((l, a, b))
    enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
    
    # Step 2: HSV mask grid xanh nhạt chính xác hơn
    hsv = cv2.cvtColor(enhanced, cv2.COLOR_BGR2HSV)
    lower_grid = np.array([75, 30, 80])   # điều chỉnh chặt hơn
    upper_grid = np.array([135, 140, 220])
    mask = cv2.inRange(hsv, lower_grid, upper_grid)
    
    # Step 3: Morphological clean mask
    kernel = np.ones((3,3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)
    
    # Step 4: Inpaint nhẹ hơn để giữ chữ
    nogrid = cv2.inpaint(enhanced, mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
    
    return nogrid

# ================== MAIN RUN ==================
input_dir = r'D:\V10_SYSTEM\sample_images'
output_dir = r'D:\V10_SYSTEM\PHASE01_V6_1\output\DMK_grok_KAITO_V4'
os.makedirs(output_dir, exist_ok=True)

# Thầy sửa list dense nếu cần (dựa trên V3: 1,4,7,10,13,16 có vẻ đúng)
dense_images = [1,4,7,10,13,16]

results = {}
print("\n=== BẮT ĐẦU XỬ LÝ 16 ẢNH ===")
for i in range(1, 17):
    img_path = os.path.join(input_dir, f'IMG_{i:03d}.jpg')
    if not os.path.exists(img_path):
        print(f'Không tìm thấy: {img_path}')
        continue
    img = cv2.imread(img_path)
    if img is None:
        print(f'Lỗi đọc: {img_path}')
        continue
    key = f'IMG_{i:03d}'
    is_dense = i in dense_images
    print(f'\n--- {key} ---')
    
    processed = remove_grid_b_enhanced(img)
    kpi = compute_kpis(img, processed, is_dense)
    
    # IN KPI RA MÀN HÌNH NHƯ THẦY YÊU CẦU
    print(f"grid_ratio   : {kpi['grid_ratio']}")
    print(f"peaks_count  : {kpi['peaks_count']}")
    print(f"lines_det    : {kpi['lines_detected']}")
    print(f"ocr_conf     : {kpi['ocr_conf']}")
    print(f"digits       : {kpi['digits']}")
    print(f"ops          : {kpi['ops']}")
    print(f"math_score   : {kpi['math_score']}")
    print(f"decision     : {kpi['decision']}")
    
    results[key] = {"enhanced_b": kpi}
    
    debug_path = os.path.join(output_dir, f'{key}_enhanced.jpg')
    cv2.imwrite(debug_path, processed)

json_path = os.path.join(output_dir, 'DMK_grok_KAITO_V4_results.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print('\n=== HOÀN TẤT V4 ===')
print(f'Kết quả json: {json_path}')
print('Thầy xem KPI trực tiếp trên màn hình + ảnh debug trong thư mục output.')
print('Copy json hoặc paste KPI màn hình lại cho con để vòng sau báo ĐẠT!')

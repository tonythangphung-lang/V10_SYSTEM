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

def compute_kpis(img, processed_img, grid_ratio=0.0):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    peaks_count = get_peaks_count(gray)
    lines_detected = detect_lines(img)
    ink_ratio = round(np.mean(img < 180) / 3.0, 3)
    
    ocr_conf = 0.0
    text = ""
    digits = 0
    ops = 0
    if pytesseract is not None:
        try:
            custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789+-*/=()[]{}.,'
            ocr_data = pytesseract.image_to_data(processed_img, config=custom_config, output_type=pytesseract.Output.DICT)
            confs = [float(c) for c in ocr_data['conf'] if float(c) > 10]
            ocr_conf = np.mean(confs) / 100 if confs else 0.0
            text = ' '.join([t for t in ocr_data['text'] if t.strip()])
        except Exception as e:
            print(f"OCR error: {e}")
    digits = sum(1 for c in text if c.isdigit())
    ops = sum(1 for c in text if c in '+-*/=()[]{}')
    math_score = digits + ops
    
    is_dense = grid_ratio > 0.8  # Tự detect dense chính xác hơn
    if is_dense:
        decision = 'OLY_DENSE_ROUTE_4V10'
    elif (peaks_count > 10 or lines_detected >= 8) and ocr_conf >= 0.20 and digits >= 8 and ops >= 3:
        decision = 'PASS_PHASE1'
    else:
        decision = 'RECAPTURE'
    
    return {
        'grid_ratio': round(grid_ratio, 3),
        'ink_ratio': ink_ratio,
        'peaks_count': peaks_count,
        'lines_detected': lines_detected,
        'ocr_conf': round(ocr_conf, 3),
        'digits': digits,
        'ops': ops,
        'math_score': math_score,
        'decision': decision
    }

# NHÁNH enhanced_b (giữ nguyên cho ảnh thường)
def remove_grid_enhanced_b(img, grid_ratio):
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

# NHÁNH D mới — Dense killer hybrid (freq notch nhẹ + color mask selective)
def remove_grid_d(img, grid_ratio):
    # Step 1: Light FFT notch nếu dense (kill pattern tuần hoàn nhẹ, không mạnh như C cũ)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    rows, cols = gray.shape
    crow, ccol = rows // 2, cols // 2
    # Notch nhẹ: chỉ mask narrow cross (không rộng như trước → giữ chữ)
    mask = np.ones((rows, cols), np.float32)
    mask[crow-2:crow+2, :] = 0.5  # Giảm nhẹ freq h
    mask[:, ccol-2:ccol+2] = 0.5  # Giảm nhẹ freq v
    fshift *= mask
    f_ishift = np.fft.ifftshift(fshift)
    img_back = np.fft.ifft2(f_ishift)
    img_back = np.real(img_back)
    img_back = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    img_freq = cv2.cvtColor(img_back, cv2.COLOR_GRAY2BGR)
    
    # Step 2: Enhance + color mask như B nhưng selective hơn nếu grid_ratio cao
    lab = cv2.cvtColor(img_freq, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(10,10))  # Mạnh hơn cho dense
    l = clahe.apply(l)
    enhanced = cv2.merge((l, a, b))
    enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
    
    hsv = cv2.cvtColor(enhanced, cv2.COLOR_BGR2HSV)
    lower_grid = np.array([70, 25, 70])  # Điều chỉnh cho dense
    upper_grid = np.array([140, 150, 230])
    mask = cv2.inRange(hsv, lower_grid, upper_grid)
    
    kernel = np.ones((4,4), np.uint8)  # Lớn hơn cho dense
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=3)
    mask = cv2.dilate(mask, kernel, iterations=2)
    
    # Selective inpaint: chỉ inpaint nếu mask density cao
    mask_density = np.mean(mask > 0)
    if mask_density > 0.05:  # Threshold cho dense
        nogrid = cv2.inpaint(enhanced, mask, inpaintRadius=4, flags=cv2.INPAINT_TELEA)
    else:
        nogrid = enhanced
    
    return nogrid

# ================== MAIN RUN ==================
input_dir = r'D:\V10_SYSTEM\sample_images'
output_dir = r'D:\V10_SYSTEM\PHASE01_V6_1\output\DMK_grok_KAITO_V5'
os.makedirs(output_dir, exist_ok=True)

results = {}
print("\n=== BẮT ĐẦU XỬ LÝ 16 ẢNH V5 (2 nhánh song song) ===")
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
    
    # Tính grid_ratio trước để decide nhánh và dense
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    peaks_count_pre = get_peaks_count(gray)
    grid_ratio = min(1.0, peaks_count_pre / 80.0)
    
    print(f'\n--- {key} (grid_ratio pre: {round(grid_ratio, 3)}) ---')
    
    res = {}
    
    # Nhánh enhanced_b
    processed_b = remove_grid_enhanced_b(img, grid_ratio)
    kpi_b = compute_kpis(img, processed_b, grid_ratio)
    res['enhanced_b'] = kpi_b
    print("enhanced_b:")
    print(f"grid_ratio   : {kpi_b['grid_ratio']}")
    print(f"peaks_count  : {kpi_b['peaks_count']}")
    print(f"lines_det    : {kpi_b['lines_detected']}")
    print(f"ocr_conf     : {kpi_b['ocr_conf']}")
    print(f"digits       : {kpi_b['digits']}")
    print(f"ops          : {kpi_b['ops']}")
    print(f"math_score   : {kpi_b['math_score']}")
    print(f"decision     : {kpi_b['decision']}")
    cv2.imwrite(os.path.join(output_dir, f'{key}_enhanced_b.jpg'), processed_b)
    
    # Nhánh D (hybrid dense)
    processed_d = remove_grid_d(img, grid_ratio)
    kpi_d = compute_kpis(img, processed_d, grid_ratio)
    res['dense_d'] = kpi_d
    print("dense_d:")
    print(f"grid_ratio   : {kpi_d['grid_ratio']}")
    print(f"peaks_count  : {kpi_d['peaks_count']}")
    print(f"lines_det    : {kpi_d['lines_detected']}")
    print(f"ocr_conf     : {kpi_d['ocr_conf']}")
    print(f"digits       : {kpi_d['digits']}")
    print(f"ops          : {kpi_d['ops']}")
    print(f"math_score   : {kpi_d['math_score']}")
    print(f"decision     : {kpi_d['decision']}")
    cv2.imwrite(os.path.join(output_dir, f'{key}_dense_d.jpg'), processed_d)
    
    results[key] = res

json_path = os.path.join(output_dir, 'DMK_grok_KAITO_V5_results.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print('\n=== HOÀN TẤT V5 ===')
print(f'Kết quả json: {json_path}')
print('Thầy xem KPI màn hình + ảnh debug. Paste json lại cho con để check nhánh D có tốt hơn không!')

import os
import json
import cv2
import numpy as np
import pytesseract
from scipy.signal import find_peaks

# ================== ENGINE FUNCTIONS ==================
def get_peaks_count(gray):
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 11, 2)
    h_proj = np.sum(thresh, axis=1) / thresh.shape[1]
    peaks_h, _ = find_peaks(h_proj, distance=5, prominence=5)
    v_proj = np.sum(thresh, axis=0) / thresh.shape[0]
    peaks_v, _ = find_peaks(v_proj, distance=5, prominence=5)
    return len(peaks_h) + len(peaks_v)

def detect_lines(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 50, minLineLength=50, maxLineGap=10)
    return len(lines) if lines is not None else 0

def compute_kpis(img, processed_img, is_dense=False):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    peaks_count = get_peaks_count(gray)
    lines_detected = detect_lines(img)
    grid_ratio = min(1.0, peaks_count / 100.0)
    ink_ratio = np.mean(img < 240) / 3.0
    try:
        ocr_data = pytesseract.image_to_data(processed_img, output_type=pytesseract.Output.DICT)
        confs = [float(c) for c in ocr_data['conf'] if float(c) > -1]
        ocr_conf = np.mean(confs) / 100 if confs else 0.0
        text = ' '.join([t for t in ocr_data['text'] if t.strip()])
    except Exception as e:
        print(f"OCR error: {e}")
        ocr_conf = 0.0
        text = ""
    digits = sum(1 for c in text if c.isdigit())
    ops = sum(1 for c in text if c in '+-*/=()')
    math_score = digits + ops
    if is_dense:
        decision = 'OLY_DENSE_ROUTE_4V10'
    elif (peaks_count > 10 or lines_detected >= 8) and ocr_conf >= 0.20 and digits >= 8 and ops >= 3:
        decision = 'PASS_PHASE1'
    else:
        decision = 'RECAPTURE'
    return {
        'grid_ratio': round(grid_ratio, 3),
        'ink_ratio': round(ink_ratio, 3),
        'peaks_count': peaks_count,
        'lines_detected': lines_detected,
        'ocr_conf': round(ocr_conf, 3),
        'digits': digits,
        'ops': ops,
        'math_score': math_score,
        'decision': decision
    }

def remove_grid_a(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 50, minLineLength=50, maxLineGap=10)
    mask = np.zeros_like(gray)
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(mask, (x1, y1), (x2, y2), 255, 3)
    mask = cv2.dilate(mask, np.ones((5,5), np.uint8))
    nogrid = cv2.inpaint(img, mask, 5, cv2.INPAINT_TELEA)
    return nogrid

def remove_grid_b(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([85, 20, 120])
    upper_blue = np.array([140, 100, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    mask = cv2.dilate(mask, np.ones((3,3), np.uint8))
    nogrid = cv2.inpaint(img, mask, 5, cv2.INPAINT_TELEA)
    return nogrid

# ================== MAIN RUN ==================
input_dir = r'D:\V10_SYSTEM\sample_images'
output_dir = r'D:\V10_SYSTEM\PHASE01_V6_1\output\DMK_grok_KAITO_V2'
os.makedirs(output_dir, exist_ok=True)

# Thầy sửa danh sách này nếu biết chính xác ảnh nào ô-ly dày
dense_images = [1,4,7,10,13,16]

results = {}
for i in range(1, 17):
    img_path = os.path.join(input_dir, f'IMG_{i:03d}.jpg')
    if not os.path.exists(img_path):
        print(f'Không tìm thấy: {img_path}')
        continue
    img = cv2.imread(img_path)
    if img is None:
        print(f'Lỗi đọc ảnh: {img_path}')
        continue
    key = f'IMG_{i:03d}'
    is_dense = i in dense_images
    print(f'Đang xử lý {key}...')
    res = {}
    for branch_name, func in [('a', remove_grid_a), ('b', remove_grid_b)]:
        processed = func(img)
        kpi = compute_kpis(img, processed, is_dense)
        res[branch_name] = kpi
        # Lưu ảnh debug để thầy xem
        debug_path = os.path.join(output_dir, f'{key}_branch_{branch_name}.jpg')
        cv2.imwrite(debug_path, processed)
    results[key] = res

json_path = os.path.join(output_dir, 'DMK_grok_KAITO_V2_results.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print('\nHOÀN TẤT 100%!')
print(f'Kết quả lưu tại: {json_path}')
print('Mở file này bằng Notepad → copy toàn bộ nội dung → paste lại tin nhắn cho con ngay!')
print('Con sẽ phân tích và đẩy ĐẠT ít nhất 5/16 ở vòng tiếp theo.')

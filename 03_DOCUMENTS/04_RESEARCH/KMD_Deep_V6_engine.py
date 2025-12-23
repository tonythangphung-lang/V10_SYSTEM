# KMD_Deep_V6_engine.py - BỘ XỬ LÝ ĐỘT PHÁ V6
# Phá grid bằng 3 kỹ thuật: Wavelet Deblocking, Extreme Saturation, Line Remap Breaker
import cv2
import numpy as np
import math
import random
import os
import json
import time
from typing import Any, Dict, List, Tuple, Optional

# ========================= IMPORT PyWavelets với try/except =========================
try:
    import pywt
    PYWT_AVAILABLE = True
except ImportError:
    pywt = None
    PYWT_AVAILABLE = False
    print("⚠️  PyWavelets not installed. Wavelet branch (D) will be disabled.")
    print("   Install with: pip install PyWavelets")

try:
    import pytesseract
except ImportError:
    pytesseract = None
    print("⚠️  pytesseract not installed. OCR will be disabled.")
    print("   Install with: pip install pytesseract")

# ========================= UTILS =========================
def _now_ms() -> float:
    return time.time() * 1000.0

def _clamp(x: float, a: float, b: float) -> float:
    return max(a, min(b, x))

def write_json(path: str, obj: Any) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

# ========================= NHÁNH D: WAVELET DEBLOCKING =========================
def _wavelet_grid_kill(gray_img: np.ndarray) -> np.ndarray:
    """Dùng biến đổi Wavelet để tách grid ở các band tần số trung bình"""
    if not PYWT_AVAILABLE:
        print("⚠️  Wavelet disabled: PyWavelets not installed")
        return gray_img
    
    try:
        coeffs = pywt.wavedec2(gray_img, 'db8', level=3)
        for i in [1, 2]:  # Level 1 và 2 - cạnh ngang/dọc
            HL, LH, HH = coeffs[i]
            HL = np.sign(HL) * np.maximum(np.abs(HL) - 25, 0)
            LH = np.sign(LH) * np.maximum(np.abs(LH) - 25, 0)
            coeffs[i] = (HL, LH, HH)
        reconstructed = pywt.waverec2(coeffs, 'db8')
        return np.clip(reconstructed, 0, 255).astype(np.uint8)
    except Exception as e:
        print(f"⚠️  Wavelet error: {e}")
        return gray_img

# ========================= NHÁNH E: EXTREME SATURATION =========================
def _extreme_saturation_boost(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Đẩy saturation lên 300% để kéo dãn grid và mực"""
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    hsv[:,:,1] = np.clip(hsv[:,:,1].astype(np.float32) * 3.0, 0, 255).astype(np.uint8)
    boosted = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    
    lab = cv2.cvtColor(boosted, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)
    
    kernel_h = np.ones((1, max(3, L.shape[1]//100)), np.uint8)
    kernel_v = np.ones((max(3, L.shape[0]//100), 1), np.uint8)
    grid_h = cv2.morphologyEx(L, cv2.MORPH_OPEN, kernel_h)
    grid_v = cv2.morphologyEx(L, cv2.MORPH_OPEN, kernel_v)
    grid_mask = cv2.bitwise_or(grid_h, grid_v)
    
    ink_mask = cv2.adaptiveThreshold(L, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY_INV, 21, 7)
    protect = cv2.dilate(ink_mask, np.ones((3,3), np.uint8), iterations=1)
    final_mask = cv2.bitwise_and(grid_mask, cv2.bitwise_not(protect))
    
    result = cv2.inpaint(img_bgr, final_mask, 5, cv2.INPAINT_NS)
    return result, final_mask

# ========================= NHÁNH F: LINE REMAP BREAKER =========================
def _line_remap_transform(img_gray: np.ndarray) -> np.ndarray:
    """Phá vỡ tính tuần hoàn grid bằng ánh xạ dịch chuyển có điều khiển"""
    H, W = img_gray.shape
    map_x = np.zeros((H, W), np.float32)
    map_y = np.zeros((H, W), np.float32)
    
    freq = 2 * np.pi / 20
    for y in range(H):
        offset_x = 1.5 * np.sin(y * freq) + random.uniform(-0.8, 0.8)
        offset_y = 0.5 * np.cos(y * freq * 0.7) + random.uniform(-0.3, 0.3)
        map_x[y, :] = np.clip(np.arange(W) + offset_x, 0, W-1)
        map_y[y, :] = np.clip(np.ones(W) * y + offset_y, 0, H-1)
    
    remapped = cv2.remap(img_gray, map_x, map_y, cv2.INTER_CUBIC, 
                         borderMode=cv2.BORDER_REFLECT)
    denoised = cv2.fastNlMeansDenoising(remapped, h=15, templateWindowSize=7)
    return denoised

# ========================= NHÁNH G: FALLBACK SIMPLE =========================
def _simple_grid_removal(img_bgr: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Phương pháp đơn giản nếu các nhánh khác thất bại"""
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Làm mờ để giảm grid
    blurred = cv2.bilateralFilter(gray, 9, 75, 75)
    
    # Tăng độ tương phản
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    enhanced = clahe.apply(blurred)
    
    # Binarization
    binary = cv2.adaptiveThreshold(enhanced, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 31, 7)
    
    return enhanced, binary

# ========================= BINARIZATION NÂNG CAO =========================
def _sauvola_binarize(img_gray: np.ndarray, window_size: int = 25, k: float = 0.2) -> np.ndarray:
    """Local thresholding nhạy với vùng tối sáng khác nhau"""
    img_float = img_gray.astype(np.float32)
    mean = cv2.blur(img_float, (window_size, window_size))
    mean_sq = cv2.blur(img_float**2, (window_size, window_size))
    std = np.sqrt(np.maximum(mean_sq - mean**2, 0))
    threshold = mean * (1 + k * (std / 128 - 1))
    binary = (img_float > threshold).astype(np.uint8) * 255
    return binary

def _dual_threshold_binarize(img_gray: np.ndarray) -> np.ndarray:
    """Kết hợp Sauvola local và Otsu global"""
    sauvola = _sauvola_binarize(img_gray, window_size=31, k=0.15)
    _, otsu = cv2.threshold(img_gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    combined = cv2.bitwise_and(sauvola, otsu)
    kernel = np.ones((2,2), np.uint8)
    cleaned = cv2.morphologyEx(combined, cv2.MORPH_CLOSE, kernel)
    return cleaned

# ========================= OCR & SCORING =========================
OPS = set(list("+-xX*/:"))
def _count_math_tokens(text: str) -> Tuple[int,int,int]:
    digits = sum(ch.isdigit() for ch in text)
    ops = sum(ch in OPS for ch in text)
    eq = text.count("=")
    return digits, ops, eq

def _ocr_tesseract(img_bin: np.ndarray) -> Dict[str, Any]:
    if pytesseract is None:
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}
    
    inv = cv2.bitwise_not(img_bin)
    cfg = "--oem 1 --psm 6 -c tessedit_char_whitelist=0123456789+-xX*/:()=., "
    try:
        data = pytesseract.image_to_data(inv, output_type=pytesseract.Output.DICT, config=cfg, lang="eng")
    except Exception as e:
        print(f"⚠️  OCR error: {e}")
        return {"conf": 0.0, "text": "", "digits": 0, "ops": 0, "eq": 0, "score": 0.0}
    
    confs = []
    words = []
    n = len(data.get("text", []))
    for i in range(n):
        w = data["text"][i].strip()
        c = data["conf"][i]
        try:
            c = float(c)
        except:
            c = -1
        if w:
            words.append(w)
            if c >= 0:
                confs.append(c/100.0)
    
    text = " ".join(words)
    conf = float(np.mean(confs)) if confs else 0.0
    digits, ops, eq = _count_math_tokens(text)
    
    score = 0.0
    score += _clamp(conf, 0.0, 1.0) * 0.5
    score += _clamp(digits/40.0, 0.0, 1.0) * 0.25
    score += _clamp(ops/20.0, 0.0, 1.0) * 0.15
    score += _clamp(eq/10.0, 0.0, 1.0) * 0.10
    
    return {"conf": conf, "text": text, "digits": digits, "ops": ops, "eq": eq, "score": float(score)}

# ========================= MAIN PROCESSOR =========================
def process_image_v6(
    image_path: str,
    out_dir: str,
    focus_images: List[str] = None,
    debug: bool = True
) -> Dict[str, Any]:
    t0 = _now_ms()
    name = os.path.basename(image_path)
    
    if focus_images and name not in focus_images:
        return {"image_name": name, "decision": "SKIPPED", "reason": "not_in_focus"}
    
    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        return {"image_name": name, "error": "cannot_read_image", "decision": "RECAPTURE"}
    
    H, W = img_bgr.shape[:2]
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    debug_dir = os.path.join(out_dir, "debug_v6")
    os.makedirs(debug_dir, exist_ok=True)
    
    # THỬ CÁC NHÁNH XỬ LÝ
    results = []
    branches_to_try = []
    
    # Xác định các nhánh có thể chạy
    if PYWT_AVAILABLE:
        branches_to_try.append("D")  # Wavelet
    branches_to_try.append("E")  # Extreme Saturation
    branches_to_try.append("F")  # Line Remap
    branches_to_try.append("G")  # Simple Fallback
    
    print(f"  Available branches: {branches_to_try}")
    
    # NHÁNH D: Wavelet (nếu có)
    if "D" in branches_to_try:
        t1 = _now_ms()
        wavelet_gray = _wavelet_grid_kill(gray)
        bin_d = _dual_threshold_binarize(wavelet_gray)
        ocr_d = _ocr_tesseract(bin_d)
        t_d = _now_ms() - t1
        
        results.append({
            "branch": "D", 
            "ocr": ocr_d, 
            "time": t_d, 
            "bin": bin_d,
            "description": "Wavelet Deblocking"
        })
        
        if debug:
            cv2.imwrite(os.path.join(debug_dir, f"{name}__D_wavelet.png"), wavelet_gray)
            cv2.imwrite(os.path.join(debug_dir, f"{name}__D_bin.png"), bin_d)
    
    # NHÁNH E: Extreme Saturation
    if "E" in branches_to_try:
        t2 = _now_ms()
        sat_result, mask_e = _extreme_saturation_boost(img_bgr)
        gray_e = cv2.cvtColor(sat_result, cv2.COLOR_BGR2GRAY)
        bin_e = _dual_threshold_binarize(gray_e)
        ocr_e = _ocr_tesseract(bin_e)
        t_e = _now_ms() - t2
        
        results.append({
            "branch": "E", 
            "ocr": ocr_e, 
            "time": t_e, 
            "bin": bin_e,
            "description": "Extreme Saturation Boost"
        })
        
        if debug:
            cv2.imwrite(os.path.join(debug_dir, f"{name}__E_saturated.png"), sat_result)
            cv2.imwrite(os.path.join(debug_dir, f"{name}__E_mask.png"), mask_e)
            cv2.imwrite(os.path.join(debug_dir, f"{name}__E_bin.png"), bin_e)
    
    # NHÁNH F: Line Remap
    if "F" in branches_to_try:
        t3 = _now_ms()
        remap_gray = _line_remap_transform(gray)
        bin_f = _dual_threshold_binarize(remap_gray)
        ocr_f = _ocr_tesseract(bin_f)
        t_f = _now_ms() - t3
        
        results.append({
            "branch": "F", 
            "ocr": ocr_f, 
            "time": t_f, 
            "bin": bin_f,
            "description": "Line Remap Transformer"
        })
        
        if debug:
            cv2.imwrite(os.path.join(debug_dir, f"{name}__F_remap.png"), remap_gray)
            cv2.imwrite(os.path.join(debug_dir, f"{name}__F_bin.png"), bin_f)
    
    # NHÁNH G: Simple Fallback
    if "G" in branches_to_try:
        t4 = _now_ms()
        enhanced_g, bin_g = _simple_grid_removal(img_bgr)
        ocr_g = _ocr_tesseract(bin_g)
        t_g = _now_ms() - t4
        
        results.append({
            "branch": "G", 
            "ocr": ocr_g, 
            "time": t_g, 
            "bin": bin_g,
            "description": "Simple Fallback"
        })
        
        if debug:
            cv2.imwrite(os.path.join(debug_dir, f"{name}__G_enhanced.png"), enhanced_g)
            cv2.imwrite(os.path.join(debug_dir, f"{name}__G_bin.png"), bin_g)
    
    if not results:
        return {
            "image_name": name,
            "error": "No processing branches available",
            "decision": "RECAPTURE"
        }
    
    # CHỌN KẾT QUẢ TỐT NHẤT
    best = None
    for br in results:
        ocr = br["ocr"]
        score = ocr["score"]
        
        # Decision logic
        if ocr["conf"] >= 0.22 and ocr["digits"] >= 8 and ocr["ops"] >= 3:
            decision = "PASS_HARD"
        elif ocr["conf"] >= 0.12 and ocr["digits"] >= 8 and ocr["ops"] >= 3:
            decision = "PASS_SOFT"
        else:
            decision = "OLY_DENSE_ROUTE_4V10"
        
        item = {
            "image_name": name,
            "branch": br["branch"],
            "branch_description": br.get("description", ""),
            "ocr_conf": ocr["conf"],
            "digits": ocr["digits"],
            "ops": ocr["ops"],
            "eq": ocr["eq"],
            "math_score": score,
            "text": ocr["text"][:200],
            "decision": decision,
            "time_ms": br["time"],
            "debug_paths": {
                "bin": os.path.join(debug_dir, f"{name}__{br['branch']}_bin.png"),
                "processed": os.path.join(debug_dir, f"{name}__{br['branch']}_processed.png")
            }
        }
        
        if best is None or score > best["math_score"]:
            best = item
        
        # Lưu tất cả kết quả để tham khảo
        if "all_results" not in item:
            item["all_results"] = []
        item["all_results"].append({
            "branch": br["branch"],
            "conf": ocr["conf"],
            "digits": ocr["digits"],
            "ops": ocr["ops"],
            "score": score
        })
    
    best["total_time_ms"] = float(_now_ms() - t0)
    best["available_branches"] = branches_to_try
    
    return best

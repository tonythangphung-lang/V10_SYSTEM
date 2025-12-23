import os
import cv2
import numpy as np

# Cấu hình định danh KMD
INPUT_DIR = r'D:\V10_SYSTEM\sample_images'
OUTPUT_DIR = r'D:\V10_SYSTEM\PHASE01_V6_1\output'

def execute_destruction_v2():
    for i in range(1, 17):
        filename = f"IMG_{i:03d}.jpg"
        path = os.path.join(INPUT_DIR, filename)
        if not os.path.exists(path): continue
        
        # Chạy động cơ Adaptive FFT
        result = kill_grid_adaptive_gemini_v2(path)
        
        if result is not None:
            # Lưu file với hậu tố Gemini_V2 để thầy so sánh với GPT/Grok
            save_path = os.path.join(OUTPUT_PATH, f"DESTORYER_Gemini_V2_{filename}")
            cv2.imwrite(save_path, result)
            
            # Tính toán Math Score sơ bộ
            # Một ảnh "thắng" AI khác khi lọc sạch grid mà vẫn giữ được nét liền của chữ
            print(f"-> Target {filename}: KMD V2 DEPLOYED.")

if __name__ == "__main__":
    execute_destruction_v2()

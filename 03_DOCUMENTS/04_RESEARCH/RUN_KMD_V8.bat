@echo off
chcp 65001 >nul
echo ========================================
echo   KMD_DEEP_V8 - GRID KILL EXTREME
echo ========================================
echo.

REM Kiểm tra thư mục
if not exist "D:\V10_SYSTEM\sample_images\IMG_001.jpg" (
    echo ❌ Không tìm thấy ảnh mẫu!
    echo Kiểm tra: D:\V10_SYSTEM\sample_images\IMG_001.jpg
    pause
    exit /b 1
)

REM Tạo thư mục output
if not exist "D:\V10_SYSTEM\PHASE01_V6_1\output_v8" (
    mkdir "D:\V10_SYSTEM\PHASE01_V6_1\output_v8"
)

echo [1] Đang chạy KMD_DEEP_V8 trên 5 ảnh trọng điểm...
echo     IMG_001.jpg, IMG_003.jpg, IMG_006.jpg, IMG_010.jpg, IMG_014.jpg
echo.
cd /d "D:\V10_SYSTEM\PHASE01_V6_1"
python KMD_DEEP_V8_main.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output_v8" --focus

echo.
echo ========================================
echo.
if exist "D:\V10_SYSTEM\PHASE01_V6_1\output_v8\KMD_DEEP_V8_summary.json" (
    echo [2] Đã tạo summary file. Kiểm tra kết quả!
) else (
    echo [2] ❌ Không tạo được summary file!
)

echo.
echo [3] Nếu kết quả tốt, chạy toàn bộ 16 ảnh:
echo     python KMD_DEEP_V8_main.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output_v8"
echo.
pause

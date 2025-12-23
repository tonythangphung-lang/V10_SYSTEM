@echo off
chcp 65001 > nul
echo ========================================
echo   KMD_DEEP_V6 - BÁC HỌC ĐIÊN PHÁ GRID
echo ========================================
echo.

REM Kiểm tra thư mục đầu vào
if not exist "D:\V10_SYSTEM\sample_images\IMG_001.jpg" (
    echo ❌ Không tìm thấy thư mục sample_images!
    echo Vui lòng kiểm tra đường dẫn: D:\V10_SYSTEM\sample_images\
    pause
    exit /b 1
)

echo [1] Test nhanh 5 ảnh trọng điểm...
echo Đang xử lý: IMG_001.jpg, IMG_003.jpg, IMG_006.jpg, IMG_010.jpg, IMG_014.jpg
echo.
python KMD_Deep_V6_main.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output_v6" --focus

echo.
echo ========================================
echo.
echo [2] Nếu kết quả tốt, chạy lệnh sau để xử lý toàn bộ 16 ảnh:
echo     python KMD_Deep_V6_main.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output_v6" --all
echo.
echo [3] Hoặc chạy lệnh riêng từ PowerShell:
echo     cd D:\V10_SYSTEM\PHASE01_V6_1
echo     python KMD_Deep_V6_main.py --in_dir "D:\V10_SYSTEM\sample_images" --out_dir "D:\V10_SYSTEM\PHASE01_V6_1\output_v6" --focus
echo.
pause

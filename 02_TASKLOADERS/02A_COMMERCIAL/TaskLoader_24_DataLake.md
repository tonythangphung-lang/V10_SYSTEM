# TASK 24 – DỮ LIỆU TRUNG TÂM V10 (DATA LAKE)

## 1. Mục tiêu
Xây một kho dữ liệu chuẩn để:
- gom mọi bài học sinh,
- lưu log tiến bộ,
- lưu mẫu lỗi,
- huấn luyện V10.

## 2. Cấu trúc thư mục
DataLake/
 ├── raw_images/
 ├── processed/
 ├── annotations/
 ├── v10_learning_log/
 └── clusters/

## 3. Output
- DataMap.json
- StorageIndex.md
- Ảnh/minh hoạ file mẫu

## 4. KPI
- 10.000 ảnh đầu tiên → không trùng lặp
- Query tốc độ < 200ms

# TASK 14 – BILLING & TOKEN ENGINE  
### V10 Minh – Hệ Tính Phí Thương Mại

## 1. Mục tiêu
- Tính tiền 500đ/bài theo từng bước xử lý.
- Sinh hoá đơn tự động, báo cáo tháng.

## 2. Cơ chế tính phí
OCR + LineSeg: 200đ  
Reasoning + ErrorFinding: 200đ  
Feedback + Score: 100đ  

## 3. Output
- Invoice.json
- MonthlyReport.csv
- UsageSummary.json

## 4. Quy trình
1. Ghi log từng bài.
2. Tính tổng token tiêu thụ.
3. Tạo bảng tổng hợp theo giáo viên / lớp / tháng.
4. Xuất file và gửi email tự động.

## 5. Thành phần kỹ thuật
- BillingTracker  
- TokenEstimator  
- CSVReportGenerator  


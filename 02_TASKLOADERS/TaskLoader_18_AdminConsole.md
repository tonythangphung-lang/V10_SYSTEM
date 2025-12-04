# TASK 18 – ADMIN CONSOLE (V10 – MINH)

## 1. Mục tiêu
- Bảng điều khiển dành cho Trung tâm hoặc Trường học.
- Quản lý giáo viên, học sinh, quota, hóa đơn, tải hệ thống.

## 2. Input
- UsageSummary.json
- MonthlyBilling.csv
- LoadBalancerLog.json

## 3. Output
- AdminDashboard.html
- SystemHealthReport.json

## 4. Chức năng chính
1. Theo dõi tải 4 V10 theo thời gian thực.
2. Quản lý gói dịch vụ (200 – 500 – 2000 bài).
3. Theo dõi chi phí theo lớp, theo giáo viên.
4. Cảnh báo: V10 quá tải / lỗi bất thường.

## 5. KPI
- Dashboard refresh mỗi 5 giây
- Sai số thống kê < 1%

## 6. Thành phần kỹ thuật
- SystemMonitor
- BillingManager
- UserManagementEngine


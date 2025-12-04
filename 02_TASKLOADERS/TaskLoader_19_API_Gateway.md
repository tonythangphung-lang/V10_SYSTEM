# TASK 19 – API GATEWAY (V10 – MINH)

## 1. Mục tiêu
- Kết nối hệ thống chấm bài với các ứng dụng bên ngoài:
  Zalo, Website Trung tâm, App Học sinh.

## 2. Input
HTTP Request:
- /upload
- /grade
- /feedback
- /payment

## 3. Output
JSON Response:
- grade_result
- error_overlay_url
- report_url
- billing_info

## 4. Chức năng chính
1. Xác thực token từng giáo viên.
2. Truyền file ảnh an toàn – chống tấn công.
3. Kết nối tới Task 1–15 và trả kết quả.
4. Logging đầy đủ mọi request.

## 5. KPI
- 3000 requests/giờ
- Thời gian phản hồi API < 800ms

## 6. Thành phần kỹ thuật
- AuthLayer
- RateLimiter
- SecureFilePipeline
- UnifiedRouter


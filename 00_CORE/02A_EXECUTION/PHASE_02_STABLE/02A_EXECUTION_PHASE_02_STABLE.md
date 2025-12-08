02A — PHASE 02: EXECUTION PLAN (STABLE SYSTEM)
Task 07–20: Làm hệ thống ỔN ĐỊNH – CHẮC – SẠCH – TIN CẬY
🎯 MỤC TIÊU GIAI ĐOẠN 2

Sau khi Phase 01 làm hệ thống “sống”, Phase 02 giúp hệ thống:

Giảm lỗi

Tăng độ ổn định

Tăng độ tin cậy (teacher-trust)

Chuẩn hóa cấu trúc dữ liệu

Chuẩn bị cho scale 1000–10.000 bài/ngày

Kết thúc Phase 02 → V10 đạt trạng thái Production-Ready (v1.0).

───────────────────────────
7️⃣ TASK 07 — VISUALIZATION ENGINE

Mục tiêu: sinh ảnh hiển thị từng bước reasoning để giáo viên dễ hiểu.

Output:

Ảnh highlight từng step

Bản đồ bước sai

Sơ đồ reasoning

KPI:

Render ≤ 400ms/bài

Hiển thị 100% step

8️⃣ TASK 08 — REPORT ENGINE

Mục tiêu: tạo báo cáo đẹp, rõ, dễ hiểu.

Output:
report.json
report.pdf
report.txt

KPI:

Giáo viên hài lòng ≥ 85%

Có thể embed vào Zalo/FB/Website

9️⃣ TASK 09 — VALIDATION ENGINE

Mục tiêu: phát hiện sai lệch giữa module trước–sau.

Kiểm tra:

OCR vs Formula

Formula vs Reasoning

Reasoning vs Assessment

KPI:

Detect inconsistency ≥ 90%

🔟 TASK 10 — EVOLVE ENGINE

Mục tiêu: học từ lỗi của chính hệ thống.

Triển khai:

Tạo rule mới nếu 1 lỗi xuất hiện > X lần

Điều chỉnh threshold tự động

KPI:

Giảm lỗi sai lặp ≥ 20%

1️⃣1️⃣ TASK 11 — HUMAN REVIEW PANEL

Mục tiêu: giao diện để giáo viên sửa lại kết quả.

Output:

Log sửa lỗi

Bản cập nhật rule

Dữ liệu huấn luyện cho Phase 05

KPI:

Tỷ lệ sửa của GV: ≤ 15%

1️⃣2️⃣ TASK 12 — LOAD BALANCER

Mục tiêu: xử lý 1000 bài / giờ.

Triển khai:

Queue

Multi-agent

Scaling

KPI:

Trễ trung bình ≤ 2 giây

1️⃣3️⃣ TASK 13 — USER DASHBOARD

Mục tiêu: dashboard cho giáo viên.

Chức năng:

Upload nhiều bài

Xem report

Thống kê lỗi theo lớp

KPI:

UX score ≥ 85%

1️⃣4️⃣ TASK 14 — BILLING ENGINE

Mục tiêu: giá theo lượt chấm.

Mô hình:

1000đ/bài

Gói dành cho trung tâm

API usage meter

1️⃣5️⃣ TASK 15 — EVOLUTION ENGINE (DEEP)

Mục tiêu: phân tích dữ liệu để nâng cấp reasoning.

Triển khai:

Pattern mining

Lỗi theo độ khó

Chỉ số sai lặp học sinh

1️⃣6️⃣ TASK 16 — STUDENT APP

Mục tiêu: giao diện học sinh xem lại bài sai.

Chức năng:

Lịch sử bài làm

Gợi ý ôn tập

Video giải thích lỗi

1️⃣7️⃣ TASK 17 — TEACHER APP (phụ thuộc Phase 01 ổn định)

MINH TRÍ đánh giá sau.

1️⃣8️⃣ TASK 18 — ADMIN CONSOLE (phụ thuộc 01)

Quản lý toàn bộ hệ thống.

1️⃣9️⃣ TASK 19 — API GATEWAY (phụ thuộc 01)

Tích hợp với LMS, Zalo, trường học.

2️⃣0️⃣ TASK 20 — EVALUATION 100 IMAGES (phụ thuộc 01)

Bộ benchmark chuẩn.

✔ Orion — Lead Architect for Phase 02
📌 Vị trí lưu file GitHub:
/00_CORE/02A_EXECUTION/02A_EXECUTION_PHASE_02_STABLE.md

# 02A — PHASE 03: TEACHER EXPERIENCE EXECUTION
Task 21–35: Tập trung xây hệ thống GIÁO VIÊN – thành phần QUYẾT ĐỊNH V10 sống hay chết.
🎯 MỤC TIÊU TỔNG

Giáo viên phải TIN TƯỞNG tuyệt đối vào hệ thống.

Giáo viên phải THẤY RÕ GIÁ TRỊ sau 3–5 phút trải nghiệm.

Giáo viên phải KHÔNG BỊ MẤT THỜI GIAN, ngược lại tiết kiệm 70–90% công sức.

Kaito từng viết:

“Nếu không chinh phục giáo viên khó tính nhất → V10 chỉ là sản phẩm hobby.”

GIAI ĐOẠN 03 là linh hồn thương mại hóa của dự án.

───────────────────
2️⃣1️⃣ TASK 21 — EVALUATION 100 IMAGES
Mục tiêu: tạo bộ test chuẩn để đo năng lực thực chiến.
Output:

benchmark.json

Báo cáo điểm mạnh – điểm yếu

Biểu đồ lỗi theo loại bài

KPI:

Accuracy ký tự ≥ 85%

Accuracy dòng ≥ 75%

Lỗi “sai bản chất” ≤ 5%

2️⃣2️⃣ TASK 22 — ERROR LEARNING ENGINE
Mục tiêu: học từ lỗi giáo viên sửa.
Triển khai:

Ghi lại điểm sai (coordinates)

Phân loại: OCR–Crop–LineSeg–Formula–Reasoning

Cập nhật rule tự động

KPI:

Giảm 20–30% lỗi lặp lại sau 1000 bài

2️⃣3️⃣ TASK 23 — CURRICULUM V10
Mục tiêu: tạo "bộ khung tri thức" cho V10.
Bao gồm:

50 dạng toán THCS

300 lỗi sai phổ biến

400 bước giải mẫu chuẩn

Mapping dạng bài → output structure

KPI:

Phủ được 80% dạng toán giáo viên dạy

2️⃣4️⃣ TASK 24 — DATA LAKE
Mục tiêu: kho dữ liệu tập trung, chuẩn hóa, phục vụ AI pipeline.
Chứa:

Ảnh thô

Ảnh đã crop

Ảnh segmentation

Ground truth

Report giáo viên chỉnh sửa

KPI:

Truy xuất ≤ 200ms

Không trùng dữ liệu

2️⃣5️⃣ TASK 25 — DEPLOYMENT CORE
Mục tiêu: nền tảng chạy thật, 24/7.
Yêu cầu:

Auto backup

Auto restart

Chống overload

Queue + multi-agent

KPI:

Uptime ≥ 99.5%

2️⃣6️⃣ TASK 26 — NOISE RECOVERY ENGINE
Mục tiêu: xử lý ảnh xấu, ảnh rung, ảnh tối.
Technics:

Deblur

Denoise

Auto-contrast

Shadow removal

KPI:

Tăng OCR accuracy thêm 5–8%

2️⃣7️⃣ TASK 27 — HANDWRITING DIFFICULTY SCORER
Mục tiêu: đánh giá độ khó chữ viết tay → phục vụ giáo viên & pipeline.
Output:
"handwriting_difficulty": 0–100

KPI:

Đồng thuận với giáo viên ≥ 80%

2️⃣8️⃣ TASK 28 — MULTI-V10 COOPERATION
Mục tiêu: 4V10 cùng xử lý một bài để tăng độ chắc chắn.
Triển khai:

Consensus voting

Disagreement detector

Cross-check reasoning

KPI:

Sai bản chất giảm ≥ 40%

2️⃣9️⃣ TASK 29 — OVERLAY ENGINE V2
Mục tiêu: vẽ lớp phủ lên ảnh học sinh → highlight step, highlight lỗi.
Output:

overlay.png

Layer reasoning

Layer error detection

KPI:

Giáo viên dễ hiểu ≥ 90%

3️⃣0️⃣ TASK 30 — MICRO TRIAL 40 STUDENTS
Mục tiêu: test thực chiến nhỏ để đo phản ứng.
Triển khai:

Thu 40 bài / 40 học sinh

Đo thời gian chấm bài

Đo số lỗi hệ thống / lỗi học sinh

Thu phản hồi

KPI:

Giáo viên hài lòng ≥ 85%

Tiết kiệm thời gian ≥ 70%

3️⃣1️⃣ TASK 31 — LEARNING FROM MISTAKES
Mục tiêu: module “tự học liên tục”.
Hoạt động:

Lỗi xuất hiện ≥ 3 lần → đưa vào danh sách theo dõi

Lỗi ≥ 10 lần → đề xuất rule fix

Tự động update threshold

KPI:

Số lỗi recurring giảm dần theo tuần

3️⃣2️⃣ TASK 32 — STEP CONFIDENCE ESTIMATOR
Mục tiêu: tính độ chắc chắn từng bước reasoning.
Output:
"steps": [
  {"confidence": 0.92},
  {"confidence": 0.58}
]

KPI:

Bước sai có confidence < 0.4 trong 85% trường hợp

3️⃣3️⃣ TASK 33 — RULE ALIGNMENT ENGINE
Mục tiêu: chuẩn hóa rule reasoning với curriculum.
Hoạt động:

So khớp logic chuẩn

Phát hiện lệch step

Đồng bộ với 300 lỗi sai chuẩn

3️⃣4️⃣ TASK 34 — ADAPTIVE DIFFICULTY SCALER
Mục tiêu: hệ thống tự nhận dạng độ khó bài toán.
Output:
"difficulty": "easy/medium/hard"

KPI:

Trùng khớp đánh giá giáo viên ≥ 80%

3️⃣5️⃣ TASK 35 — V10 MEMORY BANK
Mục tiêu: bộ nhớ dài hạn của hệ thống.
Chứa:

Những lỗi đặc biệt

Cách fix tốt nhất

Sai phạm phổ biến theo trường/lớp

Style chữ phổ biến vùng miền

⭐ TỔNG KẾT GIAI ĐOẠN 03

Đây là giai đoạn xây dựng niềm tin của giáo viên — nhóm khách hàng khó tính nhất nhưng quyết định phần mềm có tồn tại hay không.

Nếu Phase 03 thành công → V10 có thể:

Công bố thử nghiệm trường học

Mở API cho các trung tâm lớn

Bắt đầu scale lên 10.000 học sinh

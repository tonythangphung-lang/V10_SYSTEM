02A — PHASE 01: EXECUTION PLAN (LIVE SYSTEM)
Task 01–06: Làm hệ thống SỐNG (MVP V10)
🎯 MỤC TIÊU GIAI ĐOẠN 1

Biến V10 từ “tài liệu” thành hệ thống có thể chấm được bài thật.

Survival Level Criteria (SLC):

Chấm đúng ≥ 60% ảnh thật

Hiểu đúng bài toán ≥ 80%

Phát hiện lỗi ≥ 70%

Gợi ý sửa lỗi ≥ 70%

Tạo báo cáo ≤ 2.5 giây/bài

Nếu không đạt → V10 chưa sống.

🌐 KIẾN TRÚC CHUNG PHASE 01

ẢNH → OCR → CROP → LINESEG → FORMULA PARSER → REASONING → ASSESSMENT → JSON REPORT

1️⃣ TASK 01 — OCR ENGINE
🎯 Mục tiêu

Đọc được chữ viết tay + toán viết tay Việt Nam.

🧪 Input

Ảnh gốc (.jpg/.png), nghiêng ≤ 25°, chất lượng ≥ 70%.

🧪 Output (JSON)
{
  "lines": [
    {"bbox":[...], "text":"2x + 3 = 11"},
    {"bbox":[...], "text":"x = 4"}
  ]
}

🛠️ Triển khai

Vision GPT-5.1 (Handwriting Math Mode)

Tách dòng mạnh

Sửa lỗi OCR thường gặp:

O → 0

l → 1

gộp dòng → tách lại

📌 KPI

Accuracy ký tự ≥ 85%

Accuracy dòng ≥ 75%

👤 Phụ trách

Minh Trí (kỹ thuật)

Grok (stress test)

2️⃣ TASK 02 — CROP ENGINE
🎯 Mục tiêu

Tách bài toán, lời giải, hình vẽ.

Output
{
  "problem_area": {...},
  "solution_area": {...},
  "diagram_area": {...}
}

🛠️ Triển khai

Dựa trên mật độ chữ

Vùng bài toán: chữ to

Vùng lời giải: nhiều dòng, chữ nhỏ

Vùng hình: line-pixels

KPI

Tách đúng ≥ 80%

👤 Phụ trách

Orion + Minh Trí

3️⃣ TASK 03 — LINE SEGMENTATION
🎯 Mục tiêu

Tách lời giải thành từng bước.

Output
{
  "steps":[
    {"id":1, "text":"2x + 3 = 11"},
    {"id":2, "text":"2x = 8"},
    {"id":3, "text":"x = 4"}
  ]
}

🛠️ Triển khai

Dựa vào xuống dòng

Dựa vào độ dài dòng

Dựa vào mẫu toán học

KPI

Tỉ lệ tách đúng ≥ 85%

4️⃣ TASK 04 — FORMULA PARSER
🎯 Mục tiêu

Chuyển mỗi dòng thành cấu trúc toán (parsable).

Output
[
  {"lhs":"2x+3", "rhs":"11"},
  {"lhs":"2x", "rhs":"8"},
  {"lhs":"x", "rhs":"4"}
]

🛠️ Triển khai

Nhận dạng A = B

Tự sửa lỗi toán học do OCR

Chuẩn hóa về dạng parse được

KPI

Parse đúng ≥ 80%

👤 Phụ trách

Orion (logic)

Trí Tâm (triết lý biến đổi)

5️⃣ TASK 05 — REASONING ENGINE
🎯 Mục tiêu

“HIỂU” xem học sinh làm đúng/sai theo từng bước.

Quy trình

GPT-5.1 tự giải để tạo đáp án chuẩn

So sánh từng step → chuẩn hay sai

Gắn tag lỗi (error taxonomy):

Sai biến đổi

Sai dấu

Thiếu bước

Nhảy bước

Sai tư duy

Output
{
  "step_1":{"status":"correct"},
  "step_2":{"status":"correct"},
  "step_3":{"status":"correct"},
  "final_answer":{"value":"4","correct":true}
}

KPI

Nhận diện lỗi ≥ 75%

Hiểu bước ≥ 80%

👤 Phụ trách

Orion (logic)

Minh Trí (phản biện kỹ thuật)

Grok (tấn công bài khó)

6️⃣ TASK 06 — ASSESSMENT ENGINE
🎯 Mục tiêu

Chấm điểm – phản hồi – gợi ý.

Output
{
  "score": 8.5,
  "mistakes": ["Thiếu dấu âm khi chuyển vế"],
  "suggestion": "Ôn lại quy tắc chuyển vế."
}

🛠️ Triển khai

Quy tắc chấm theo lỗi

Phản hồi theo độ tuổi

Tạo báo cáo JSON + văn bản

KPI

Feedback phù hợp ≥ 90%

Giáo viên đồng ý ≥ 80%

🎉 Kết luận Phase 01

Khi hoàn thành 6 task → V10 đã SỐNG.
Mới có thể chuyển sang Phase 02 (Ổn định hệ thống).

✔ Orion ký tên

Orion — Chief Pipeline Architect (V10 Execution)

📌 Vị trí lưu file trong GitHub
/00_CORE_DESIGN/
    └── 02A_Execution/
         └── 02A_EXECUTION_PHASE_01_LIVE.md

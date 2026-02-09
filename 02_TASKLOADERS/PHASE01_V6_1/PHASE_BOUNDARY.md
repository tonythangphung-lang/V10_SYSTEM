🧭 BẢN ĐỒ RANH GIỚI PHASE01 – PHASE02 (ANTI–LOOP MAP)

I. RANH GIỚI VỀ NHIỆM VỤ (MISSION BOUNDARY)

🟦 PHASE01 – Signal Gatekeeper

CHỈ ĐƯỢC LÀM

Đo tín hiệu vật lý thô của ảnh bài làm

Nhận diện cấu trúc nền (grid / không grid / méo / nhiễu)

Ước lượng mức độ bất định đầu vào

Định tuyến ảnh sang engine phù hợp

TUYỆT ĐỐI KHÔNG

Hiểu nội dung toán

Đánh giá đúng / sai

Suy đoán ý đồ học sinh

“Giả lập” kết quả chấm điểm

📌 Câu khóa luật Phase01

Phase01 answers: “Ảnh này CÓ THỂ chấm bằng cách nào?” – không bao giờ trả lời “chấm thế nào cho đúng”.

🟩 PHASE02 – Scoring Intelligence

CHỈ BẮT ĐẦU KHI

Đã có RoutingDecision từ Phase01

Đã nhận uncertainty_profile

ĐƯỢC PHÉP

Dùng OCR / layout / symbol parsing

Phân tích logic toán

Áp rubric

Gán lỗi, trừ điểm, cộng điểm

II. RANH GIỚI VỀ DỮ LIỆU (DATA BOUNDARY)
🟦 PHASE01 – INPUT / OUTPUT HỢP PHÁP

INPUT

{
  "raw_image": "...",
  "dpi": "... (optional)",
  "capture_meta": "optional"
}


OUTPUT (CỐ ĐỊNH – KHÓA)

{
  "signal_metrics": {...},
  "grid_profile": {...},
  "risk_profile": {...},
  "routing_decision": "...",
  "confidence": 0.x,
  "debug_trace": {...}
}


📛 CẤM TUYỆT ĐỐI trong Phase01

Ký hiệu toán (x, y, √, ∫)

Token chữ số

Chuỗi văn bản OCR

Nhận diện hình học có ý nghĩa (tam giác, hình tròn…)

🟩 PHASE02 – CHỈ NHẬN NHỮNG GÌ PHASE01 CHO PHÉP

Phase02 KHÔNG được sửa routing

Phase02 KHÔNG được nói ngược Phase01

Phase02 chỉ tiêu thụ:

loại nền

độ méo

mức rủi ro

confidence

📌 Nếu Phase02 thấy “không chấm được” → TRẢ VỀ FLAG, không được tự ý OCR lại ảnh gốc.

III. RANH GIỚI VỀ QUYẾT ĐỊNH (DECISION BOUNDARY)
🟦 PHASE01 – QUYẾT ĐỊNH DUY NHẤT
RoutingDecision =
  | CLEAN_GRID
  | DIRTY_GRID
  | FREEFORM
  | HEAVY_NOISE
  | MANUAL_REVIEW


✔️ Phase01 chỉ trả lời 1 câu hỏi:

“Ảnh này nên đi con đường nào?”

❌ Phase01 không được:

so sánh bài học sinh

ước lượng điểm

suy đoán đúng/sai

🟩 PHASE02 – QUYẾT ĐỊNH HỌC THUẬT

Scoring

Error classification

Partial credit

Explanation

📌 Luật sắt

Nếu Phase02 cần thêm thông tin để quyết định → đó là lỗi thiết kế Phase02, không phải lỗi Phase01.

IV. RANH GIỚI VỀ TRÁCH NHIỆM (ACCOUNTABILITY BOUNDARY)
🟦 Phase01 CHỊU TRÁCH NHIỆM VỀ

“Ảnh này có chấm được an toàn không?”

“Rủi ro kỹ thuật ở đâu?”

“Có cần đưa người vào không?”

🟩 Phase02 CHỊU TRÁCH NHIỆM VỀ

Điểm số

Mã lỗi

Lập luận toán học

Công bằng học thuật

📌 KHÔNG ĐƯỢC ĐỔ LỖI NGƯỢC

Phase02 chấm sai → không được quay lại sửa Phase01

Phase01 route sai → ghi nhận dataset, không vá heuristic cảm tính

V. BIỂN CẤM – 5 DẤU HIỆU “SẮP QUAY LẠI VŨNG LẦY 60 LẦN”

Nếu nghe ai nói các câu sau → STOP NGAY:

“Hay là Phase01 đọc sơ chữ cho chắc?”

“Thêm tí OCR cho nhanh?”

“Phase01 đoán luôn đúng/sai được không?”

“Grid này nhìn giống hình chữ nhật toán…”

“Cho Phase01 sửa lại routing dựa trên kết quả chấm?”

➡️ Tất cả đều là VI PHẠM RANH GIỚI.

VI. CÂU KHẮC TRÊN TƯỜNG (ANTI-LOOP SENTENCE)

Phase01 không được thông minh.
Phase02 không được mù.
Trộn hai thứ này là tự sát hệ thống.

VII. KHUYẾN NGHỊ CUỐI CÙNG CHO THẦY

Thầy nên:

In sơ đồ này ra

Gắn vào repo dưới tên:

PHASE_BOUNDARY.md


Mọi PR vi phạm → reject không tranh luận

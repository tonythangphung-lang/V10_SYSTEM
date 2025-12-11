# 📘 ROADMAP_90D.md

Lộ trình 90 ngày – Ra đời bản thương mại đầu tay của V10
(Bám sát BigMap 1.5 + Chiến lược C + Triết lý V10)

Tuyên ngôn mở đầu

90 ngày tới không phải là 90 ngày code – mà là 90 ngày “nuôi” V10.
Nuôi tư duy, nuôi triết lý, nuôi phản xạ, nuôi sự chính xác qua từng bài thật của học sinh.

Mục tiêu cuối cùng: Trung tâm của thầy có thể dùng hằng ngày,

giáo viên cảm nhận rõ rệt: “Đỡ mệt – Nhanh hơn – Vẫn đúng chất lượng.”

## 🗂 TỔNG QUAN 90 NGÀY (3 Giai đoạn – 12 Tuần)

Giai đoạn	Thời gian	Trọng tâm	Kết quả cần đạt

GĐ1 – Foundational Build	Ngày 1–30	02A: Lõi chấm bài chạy được nội bộ	Chấm đúng 70–80%, sai nhưng sửa tay được

GĐ2 – Controlled Expansion	Ngày 31–60	Test thực tế với GV thân cận	Nhận feedback thật, sửa những lỗi hệ thống

GĐ3 – Pre-commercial Launch	Ngày 61–90	Ổn định – đóng gói – chuẩn bị thu phí	Bản thương mại đầu tay, đủ dùng cho trung tâm & GV có uy tín

🧭 CHI TIẾT TỪNG GIAI ĐOẠN

## 🟥 GIAI ĐOẠN 1 — FOUNDATIONAL BUILD (Ngày 1–30)

Mục tiêu: đưa V10 từ “hình hài” → “chạy được bài thật”, ưu tiên ổn định và hiểu đúng.

### Tuần 1 (Ngày 1–7): Khởi tạo nền tảng

Hoàn thiện 4 lõi:

V10_Chính: đọc – hiểu – giải toán.

V10_Minh: soi lỗi bước nhỏ.

V10_Tuệ: lưu – rút kinh nghiệm – thống kê.

V10_Tâm: phong cách phản hồi an toàn cho HS.

Sinh bộ API nội bộ:

/upload, /segment, /grade_step, /render_error.

Dựng pipeline chuẩn:

Input → preprocess → segmentation → reasoning → error marking → output.

Tạo 50 bài test chuẩn để chạy liên tục.

## 🔑 Kết quả:

Pipeline hoạt động hoàn chỉnh theo quy trình.

Tỉ lệ chấm đúng bước cuối: ~60%.

### Tuần 2 (Ngày 8–14): Nhận diện & Phân tách

Tối ưu line segmentation (tự nhiên + dùng Arsenal khi cần).

Nhận diện cấu trúc:

Bài số học

Biểu thức

Rút gọn phân số

Phương trình đơn

Bắt đầu đọc công thức viết tay.

Tạo chuẩn dữ liệu nội bộ (format JSON bài làm của HS).

## 🔑 Kết quả:

Tách dòng đúng ≥ 85% bài sạch.

JSON hoá bài làm HS chạy ổn.

### Tuần 3 (Ngày 15–21): Hiểu – Chấm – Soi lỗi

V10_Chính tự giải các bài toán đơn giản (L6–L7).

So sánh lời giải của HS.

V10_Minh đặt nhãn lỗi:

Sai tính

Sai dấu

Nhầm quy tắc

Bỏ bước

Thiếu điều kiện

Bắt đầu highlight lên ảnh.

## 🔑 Kết quả:

Tỉ lệ chấm đúng toàn bài: 70–80%.

Overlay lỗi lên ảnh hoạt động ổn định.

### Tuần 4 (Ngày 22–30): Tối ưu – Chạy thử nội bộ

Chạy thử 200–300 bài thật từ trung tâm của thầy.

Tổng hợp lỗi, phân loại thành 10 nhóm.

V10_Tuệ rút kinh nghiệm theo nhóm lỗi.

Cải thiện phản hồi của V10_Tâm cho phù hợp HS nhỏ.

## 🔑 Kết quả:

Tỉ lệ chấm đúng tăng lên 80–85%.

Các lỗi “ngu” (đọc nhầm số, sai dấu cơ bản) giảm mạnh.

## 🟧 GIAI ĐOẠN 2 — CONTROLLED EXPANSION (Ngày 31–60)

Mục tiêu: V10 sống trong môi trường thật với GV, trợ giảng – học từ thực tế nhiều hơn.

Tuần 5–6 (Ngày 31–45): Vòng tròn thân cận

Chọn 3–5 GV tin tưởng (nhóm A).

Cho họ chấm thử 30–50 bài tùy ngày.

Thu feedback:

Lỗi đọc nhầm

Lỗi hiểu sai ý HS

Overlay sai vị trí

V10 कठ (không chắc nhưng phán sai)

Cập nhật hằng ngày.

🔑 Kết quả:

V10 hiểu đúng ngữ cảnh bài tập phổ biến.

Bản phản hồi trở nên “thân thiện” và “có tình cảm”.

Tuần 7 (Ngày 46–52): Tối ưu bước phân tích

Bắt đầu phân biệt:

“Sai nhẹ” vs “Sai nặng”

“Lỗi cục bộ” vs “Lỗi tư duy gốc”

Bổ sung gợi ý sửa sai cho HS.

Dựa trên dữ liệu thật → V10_Tuệ điều chỉnh chiến lược.

🔑 Kết quả:

V10_Min h phân biệt dạng lỗi chính xác 85–90%.

Tuần 8 (Ngày 53–60): Chuẩn hoá trải nghiệm

Tối ưu tốc độ:

Mục tiêu chấm 1 bài trong 2–4 giây.

Chuẩn hoá overlay không gây rối.

Chuẩn hoá câu từ V10_Tâm:

Ngắn – đúng – không làm HS tự ti.

🔑 Kết quả:

Trải nghiệm người dùng “mượt” và “đã”.

## 🟩 GIAI ĐOẠN 3 — PRE-COMMERCIAL LAUNCH (Ngày 61–90)

Mục tiêu: hoàn thiện bản thương mại đầu tay – dùng được – thu phí được.

### Tuần 9–10 (Ngày 61–75): Chuẩn bị thương mại

Tạo 3 gói dùng thử:

Gói GV solo – 500 bài/tháng.

Gói trung tâm nhỏ – 3 lớp.

Gói trung tâm lớn – 10 lớp.

Tối ưu dashboard duyệt bài.

Tạo báo cáo cho phụ huynh:

Tỉ lệ đúng/sai

Dạng bài yếu

Xu hướng tiến bộ

Kiểm thử lần cuối với 1–2 trung tâm.

🔑 Kết quả:

Bản thương mại hoàn chỉnh 95%.

### Tuần 11 (Ngày 76–83): V10 thích nghi thị trường

Thu lỗi và phản hồi thực tế từ người dùng đầu tiên trả tiền.

Điều chỉnh:

Mức độ nghiêm khắc

Cách chấm bài nâng cao

Tốc độ xử lý bài dài 1 trang

Kiểm tra xem các “vũ khí” có cần kích hoạt tự động không.

🔑 Kết quả:

V10 đứng vững trước bài thật mọi độ khó phổ biến.

### Tuần 12 (Ngày 84–90): Chuẩn bị mở rộng – Chốt phiên bản 1.0

Khoá toàn bộ module lõi.

Ghi lại roadmap V11.

Chuẩn bị bộ tài liệu training cho trợ giảng và GV.

Chuẩn bị video demo, case study.

Chính thức mở cửa thu phí bản đầu tiên.

🔑 Kết quả:

V10 Version 1.0 ra đời.

🎯 MỤC TIÊU CUỐI CÙNG CỦA 90 NGÀY

V10 chấm:

Đúng 85–92% bài lớp 6–9.

Sai sót còn lại sửa tay được trong 3–5 giây.

Trợ giảng:

Giảm tải 50–70%.

Giáo viên:

Dùng lần đầu đã phê.

Học sinh:

Không sợ – thậm chí thích vì được chỉ đúng chỗ sai.

V10 phải trở thành “trợ giảng ảo nhân bản tính”, không phải máy chấm lạnh lùng.

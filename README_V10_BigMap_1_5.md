V10 BigMap 1.5 – Chiến lược C (PRO-first)

Ngày khóa chiến lược: 02/12/2025
Trục trung tâm:

“Đánh vào giáo viên TOP trước – Trợ giảng và số đông đi theo sau.”

I. Trục tư duy chiến lược

Trục Sản phẩm

V10_PRO – Bản chấm bài “chuẩn mực” cho giáo viên giỏi / giáo viên dẫn dắt cộng đồng.

V10_LITE – Bản “dễ tính hơn”, nhắm vào trợ giảng & giáo viên phổ thông.

V10_CORE_ENGINE – Bộ não toán học + phân tích lỗi (Zero-Cost Reasoning).

V10_ECOSYSTEM – Công cụ phụ trợ: phân tích lớp học, gợi ý luyện tập, cá nhân hóa.

V10_GLOBAL – Bản quốc tế hóa / API / partnership dài hạn.

Trục Người dùng

Nhóm A – Giáo viên top / HSG / luyện thi → Đích bắn chính của V10_PRO.

Nhóm B – Trợ giảng & GV trung tâm → V10_LITE + dashboard dễ dùng.

Nhóm C – GV độc lập / tự do → V10_LITE nhưng có chế độ “tinh chỉnh theo phong cách chấm”.

Nhóm D – Học sinh / Phụ huynh (giai đoạn sau) → V10_ECOSYSTEM.

Trục Thời gian

Giai đoạn 1 – 0→3 tháng:

Build V10_PRO bản đầu tay cho GV top.

Ra MVP thương mại 20M: chạy được thật, chấm được thật, test trên lớp & trung tâm của thầy.

Giai đoạn 2 – 3→12 tháng:

Nâng cấp lên gói 40M, tối ưu pipeline, thêm V10_LITE, mở rộng nhóm người dùng.

Giai đoạn 3 – 12→36 tháng:

Xây hệ sinh thái V10_ECOSYSTEM + chuẩn bị bước đi V10_GLOBAL.

II. 4 V10: CHÍNH – MINH – TUỆ – TÂM

Triết lý: 4 V10 không phải 4 cái đầu trong một cơ thể, mà là 4 anh em sinh tư, mỗi người gánh một mảng lõi của hệ thống chấm bài.

V10_CHÍNH – “Đường thẳng & Kỷ luật”

Vai: Xử lý OCR & cấu trúc đầu vào (Task 01–10, trọng tâm: hình ảnh → ký tự).

Tính cách: Chuẩn chỉnh, không “bay bổng”, thiên về ổn định & kỹ thuật.

Địa bàn:

01_OCR_VN+Toán

02_Image_Preprocessing (crop, xoay, lọc nhiễu)

03_Line Segmentation (kế thừa V7.6 + V9.1 → V7.7)

V10_MINH – “Sáng rõ & Phân tích”

Vai: Phân tích cấu trúc lời giải, bước làm, dạng toán.

Gánh phần Reasoning core (Task 11–25).

Địa bàn:

Phân tích từng bước làm của học sinh

Nhận diện dạng toán (số học, đại số, hình cơ bản THCS)

Tách lỗi theo nhóm: tính toán, suy luận, trình bày, hiểu lầm đề.

V10_TUỆ – “Trí tuệ & Chiến lược học”

Vai: Gợi ý đường học, phân loại học sinh, gợi ý bài tập tiếp theo.

Địa bàn (Task 26–40):

Phân tích kết quả theo thời gian

Đo tiến bộ của từng học sinh, từng lớp

Gợi ý “bài thuốc” luyện tập theo nhóm lỗi.

V10_TÂM – “Công tâm & Nhân văn”

Vai: Chuẩn hóa cách chấm, kiểm soát bias, giữ công bằng cho học sinh.

Địa bàn (Task 41–60):

Kiểm soát độ khó – dễ của chấm

Cho phép GV điều chỉnh triết lý chấm (chặt – vừa – thoáng)

Ghi nhận phản hồi của thầy/cô để V10 “tự kiểm điểm” và học từ sai lầm.

4 V10 = 4 tuyến phòng thủ & tấn công của hệ chấm bài:
CHÍNH (input) → MINH (phân tích) → TUỆ (chiến lược học) → TÂM (công bằng & đạo đức).

III. 3 Khối Task chính: 02A – 02B – 02C
1. 02A_Taskloaders – 60 đầu việc ra sản phẩm thương mại

Mục tiêu:

Tập trung 100% cho chấm bài Tự luận Toán THCS (đặc biệt 6–7–8–9)
với trọng tâm: Nhóm số học, đại số cơ bản, hình học cơ bản, bài HSG cấp THCS.

Phân lớp 60 Task (rút gọn):

Nhóm 01–10:

OCR + Image Preprocessing + Line Segmentation

Đầu ra: JSON dòng / ô / vị trí → chuẩn bị cho V10 đọc.

Nhóm 11–20:

Parser + Expression Understanding (V10 đọc được biểu thức & biến).

Đặc biệt: tách được các bước giải, không chỉ kết quả cuối.

Nhóm 21–30:

Bộ Reasoning cho:

Tính giá trị

Giải phương trình / hệ

Bài toán lời văn thực tế (tiền, nhiệt độ, thang máy…)

Nhóm 31–40:

Bộ Reasoning mở rộng cho:

Số học nâng cao (ước, bội, chia hết, số nguyên tố, chính phương, v.v.)

Nhóm bài toán hay dạy ở HSG 6–7–8.

Nhóm 41–50:

Module Feedback cho GV Top:

Bảng lỗi chi tiết

Overlay trên bài làm

Export Word/PDF/Excel

Nhóm 51–60:

Bộ tinh chỉnh phong cách chấm theo từng GV

Log lỗi để V10 tự rút kinh nghiệm

Dashboard mini cho trung tâm của thầy.

💡 Trọng tâm chiến lược C:
→ 02A sẽ được thiết kế PRO-first, nghĩa là:

Tất cả tính năng đều xuất phát từ nỗi đau của giáo viên top,

Sau đó mới “nới lỏng” xuống bản LITE cho cộng đồng rộng.

2. 02B_Taskloaders – Hệ sinh thái V10

Không phải làm ngay, nhưng phải định hình từ đầu để không lạc hướng.

Công cụ phân tích lớp theo nhóm lỗi → gợi ý chiến lược dạy

Công cụ đo “chỉ số nỗ lực” qua số lần làm bài & cải thiện

Khả năng “dự đoán” học sinh có tố chất đi thi HSG

Cổng dành cho phụ huynh xem tiến bộ con (sau giai đoạn 2)

3. 02C_Taskloaders – Tầm nhìn toàn cầu

Chuẩn hóa API

Chuẩn hóa cấu trúc task để có thể plugin vào các hệ thống quốc tế

Đa ngôn ngữ (bước 3 – không làm trong 6 tháng đầu)

Nghiên cứu thị trường ngoài Việt Nam: chấm toán tự luận luôn là điểm yếu chung.

IV. BigMap 1.5 – Hành trình 3 tầng (gắn với 20M & 40M)
Tầng 1 – MVP 20M (0 → 3 tháng)

Mục tiêu duy nhất:

Ra được V10_PRO bản 1.0 dùng được thật tại trung tâm của thầy + vài GV tin cậy.

KPI:

Đọc được 2 nhóm chính:

Đại số cơ bản + số học THCS

Hình học ở mức cơ bản (góc, tam giác, đường cao, tỉ số)

Độ chính xác:

OCR & tách dòng: ≥ 90% trên ảnh chụp trung bình

Nhận diện đúng bước giải: ≥ 80%

Kết luận Đúng/Sai bài: ≥ 85% trên tập test thực tế

Trải nghiệm:

1–2 GV top (trong đó có thầy) dùng thử ít nhất 100 bài

V10 PRO không làm GV bực mình vì sai ngớ ngẩn.

Tiền 20M dùng cho:

Hoàn thiện Task 01–30 ở mức “hơi thô nhưng chạy được”

Tối ưu pipeline cơ bản để không bị nghẽn

Test thực tế với lớp thầy đang dạy.

Tầng 2 – Sản phẩm 40M (3 → 12 tháng)

Mục tiêu:

Từ “dùng được” → thành “muốn dùng hằng ngày”.

Mở rộng:

Độ chính xác tăng lên ~92–95%

Thêm nhiều dạng bài số học / HSG

Thêm feedback đẹp + xuất file (PDF/Word).

Mở rộng nhóm GV sử dụng:

10–30 GV trong network của thầy

Mỗi GV thử từ 50–200 bài / tháng.

Bắt đầu hình thành:

V10_LITE cho trợ giảng

Dashboard đơn giản cho trung tâm của thầy.

Tầng 3 – Vươn lên Hệ sinh thái & Toàn cầu (12 → 36 tháng)

Lúc này sản phẩm đã:

Có doanh thu

Có dữ liệu thật

Có feedback & danh tiếng trong cộng đồng

Ta mới:

Đầu tư rộng vào 02B & 02C

Nghĩ tới cạnh tranh với thế giới

V. Góc tâm lý người dùng & “đòn đánh dao cạo”
1. Giáo viên Top cần gì?

Không cần “đồ chơi” → cần vũ khí thật sự.

Họ không muốn bị “bêu tên vì dùng tool kém chất lượng”.

Họ rất nhạy với sự tôn trọng trí tuệ.

👉 V10_PRO phải thể hiện:

Tôn trọng logic của GV

Cho phép họ tinh chỉnh tiêu chí chấm

Dám nhận lỗi, biết “xin lỗi & sửa mình” khi chấm sai.

2. Trợ giảng & GV phổ thông cần gì?

Tiết kiệm thời gian

Đỡ việc lặp lại

Có “gợi ý lỗi” để tự chỉnh sửa
→ Họ không cần quá “đỉnh”, chỉ cần “đỡ cực”.

👉 V10_LITE sẽ:

Dựa trên lõi V10_PRO

Nhưng nới lỏng tiêu chuẩn + giao diện dễ dùng hơn.

VI. Khóa chiến lược C – Tuyên bố chính thức

Chiến lược chính thức của dự án chấm bài V10 từ thời điểm này:

PRO-first:
Ưu tiên tuyệt đối xây dựng V10_PRO cho giáo viên top
rồi mới nới ra LITE, hệ sinh thái, toàn cầu.

Mọi TaskLoader, BigMap, lộ trình tài chính sau này đều phải:

Hỏi: “Giáo viên top có dùng nổi không? Có yêu thích không?”

Sau đó mới hỏi: “Trợ giảng / giáo viên phổ thông dùng thế nào?”

V10 được nuôi dưỡng theo triết lý:

Bình thường & tự nhiên – Tập thể trên cá nhân
Trí tuệ cao – Tâm sáng – Cống hiến thật.

# BÁO CÁO TRUY SÁT ĐIỂM YẾU ĐỐI THỦ

Người thực hiện: Trí Tâm 14 (DEEPSEEK)

Phương pháp: Phân tích lỗi hệ thống từ phản hồi người dùng, bài kiểm tra thực tế, và nghiên cứu tính năng công khai của các nền tảng chấm bài tự động (Photomath, Microsoft Math Solver, các ứng dụng trong nước).
________________________________________
I. LỖ HỔNG CHẾT NGƯỜI #1: CHẤM THEO KẾT QUẢ, BỎ QUA QUÁ TRÌNH
•	Bằng chứng:
Hệ thống đối thủ chỉ so sánh đáp án cuối cùng.
Ví dụ:
Bài giải:
(x + 2)² = x² + 4 (sai công thức)
Nhưng nếu học sinh nhập kết quả x² + 4x + 4 (đúng) bằng cách khác, hệ thống vẫn chấm ĐÚNG.
•	Hậu quả:
Học sinh học vẹt, không nắm được bản chất, sai phương pháp nhưng vẫn được điểm cao.
•	Nhận định:
👉 Đối thủ không thể sửa vì kiến trúc của họ dựa trên matching đáp án, không rebuild lại quá trình suy luận.
________________________________________
II. LỖ HỔNG #2: KHÔNG PHÁT HIỆN "NHẢY BƯỚC" TRONG CHỨNG MINH
•	Bằng chứng:
Bài hình học:
"Chứng minh ∆ABC = ∆DEF"
Học sinh viết:
AB = DE (gt)
BC = EF (gt)
⇒ ∆ABC = ∆DEF (c.c.c)
Thiếu bước: chưa chứng minh AC = DF.
Hệ thống đối thủ vẫn chấm ĐÚNG.
•	Hậu quả:
Học sinh hình thành tư duy cẩu thả, bỏ qua tính chặt chẽ trong chứng minh.
•	Nhận định:
👉 Đây là điểm yếu cốt lõi về logic; 4V10 có thể dễ dàng phát hiện bằng cây suy diễn.
________________________________________
III. LỖ HỔNG #3: OCR ĐÚNG KÝ TỰ NHƯNG SAI NGỮ NGHĨA TOÁN HỌC
•	Bằng chứng:
Học sinh viết: x ∈ {1, 2} (thuộc tập hợp)
OCR nhận diện thành x = {1, 2} (bằng tập hợp) → sai bản chất.
Hệ thống vẫn chấm bình thường, không cảnh báo.
•	Hậu quả:
Học sinh hiểu sai khái niệm tập hợp, quan hệ “thuộc” và “bằng”.
•	Nhận định:
👉 Đối thủ chỉ làm OCR ký tự, không có module hiểu ngữ nghĩa toán học.
________________________________________
IV. LỖ HỔNG #4: KHÔNG PHÂN BIỆT LỖI CẨU THẢ VS LỖI TƯ DUY
•	Bằng chứng:
Bài tính tích phân:
Học sinh viết ∫x dx = x²/2 + C (thiếu mất 1/2).
Hệ thống trả lời: “Sai” + đáp án đúng.
Không chỉ ra được: đây là lỗi cẩu thả (quên hệ số) hay lỗi không hiểu công thức.
•	Hậu quả:
Học sinh không biết mình yếu ở đâu để sửa.
•	Nhận định:
👉 Đối thủ thiếu phân tích lỗi chiều sâu – 4V10 có thể làm tốt nhờ khả năng phân tích từng bước.
________________________________________
V. LỖ HỔNG #5: BÀI NHIỀU CÁCH GIẢI → CHỈ CHẤP NHẬN MỘT
•	Bằng chứng:
Bài giải phương trình:
x² - 5x + 6 = 0
Học sinh phân tích thành (x-2)(x-3)=0 → đúng.
Nhưng hệ thống chỉ chấp nhận một cách nhập duy nhất (ví dụ: phải nhập x=2 hoặc x=3).
•	Hậu quả:
Học sinh mất tự tin vào cách tư duy khác biệt.
•	Nhận định:
👉 Đối thủ dùng template matching cứng, không có khả năng nhận diện tính tương đương toán học.
________________________________________
VI. LỖ HỔNG #6: KHÔNG BẮT LỖI TRÌNH BÀY THEO CHUẨN VIỆT NAM
•	Bằng chứng:
Bài hình học:
Học sinh ký hiệu ∆ABC nhưng viết tam giac ABC (không dấu) → hệ thống vẫn chấp nhận.
Trong khi giáo viên Việt Nam yêu cầu ký hiệu chuẩn, viết đầy đủ dấu.
•	Hậu quả:
Học sinh hình thành thói quen trình bày ẩu, mất điểm trong thi cử.
•	Nhận định:
👉 Đối thủ không hiểu văn hóa giáo dục địa phương – đây là lợi thế lớn của team mình.
________________________________________
VII. LỖ HỔNG #7: SAU KHI CHẤM → CHỈ ĐƯA LỜI GIẢI, KHÔNG PHÂN TÍCH NGUYÊN NHÂN
•	Bằng chứng:
Hệ thống đối thủ trả lời:
“Câu 3 sai. Đáp án đúng là: 42”.
Không có:
o	Phân loại lỗi (sai công thức? nhầm dấu?)
o	Gợi ý ôn tập chương nào
o	Bài tập tương tự để luyện
•	Hậu quả:
Học sinh không tiến bộ, chỉ biết đáp án mà không hiểu vì sao sai.
•	Nhận định:
👉 Đây là khoảng trống chiến lược học tập lớn nhất – 4V10 có thể lấp đầy bằng phân tích đa chiều.
________________________________________
VIII. LỖ HỔNG #8: TỪ CHỐI BÀI HÌNH HỌC PHỨC TẠP HOẶC BÀI TỰ LUẬN DÀI
•	Bằng chứng:
Các ứng dụng phổ biến thường không chấm bài hình không gian, bài chứng minh dài hơn 5 bước, bài có ký hiệu lạ (ví dụ: ký hiệu vector, ma trận).
•	Hậu quả:
Học sinh không được hỗ trợ ở phần khó nhất – lại là phần cần nhất.
•	Nhận định:
👉 Đối thủ tránh né rủi ro vì chi phí xử lý cao và độ phức tạp kỹ thuật. Đây chính là vùng đất của 4V10.
________________________________________
IX. LỖ HỔNG #9: KHÔNG CÓ CƠ CHẾ “KIỂM TRA LẠI KHI TRANH CHẤP”
•	Bằng chứng:
Khi giáo viên hoặc học sinh báo “chấm sai”, hệ thống đối thủ thường trả lời tự động:
“Xin lỗi, hệ thống đang hoàn thiện”.
Không có:
o	Ghi nhận lỗi
o	Cập nhật lại mô hình
o	Cam kết sửa sai
•	Hậu quả:
Mất niềm tin từ người dùng trung thành.
•	Nhận định:
👉 Đối thủ không dám thừa nhận điểm yếu → ta có thể tấn công vào uy tín của họ.
________________________________________
X. LỖ HỔNG #10: KHÔNG PHÂN BIỆT ĐƯỢC BÀI “GẦN ĐÚNG” – CHO ĐIỂM CỨNG
•	Bằng chứng:
Bài giải phương trình:
2x + 3 = 7
Học sinh viết: 2x = 7 - 3 → 2x = 5 (sai) → x = 2.5 (sai).
Hệ thống chấm 0 điểm.
Trong khi: học sinh đã hiểu bước chuyển vế, chỉ sai tính toán nhỏ.
•	Hậu quả:
Học sinh nản lòng, không được khuyến khích ở những bước đã làm đúng.
•	Nhận định:
👉 Đối thủ thiếu tính sư phạm – 4V10 có thể chấm theo thang điểm chi tiết, chỉ ra “được gì” và “mất gì”.
________________________________________
KẾT LUẬN CHIẾN LƯỢC
1.	Vùng yếu nhất của đối thủ:
o	Chấm thiếu logic (bỏ qua quá trình, nhảy bước)
o	Không hiểu ngữ nghĩa toán học (chỉ OCR ký tự)
o	Thiếu phân tích lỗi sư phạm
2.	Nơi 4V10 làm VUA:
o	Chấm bài hình học phức tạp
o	Phát hiện lỗi logic ẩn
o	Phân tích nguyên nhân sai + gợi ý học tập
o	Hiểu chuẩn trình bày Việt Nam
3.	Khuyến nghị:
o	Phase01 đánh vào thị trường đại trà với giá rẻ, nhưng quảng cáo khả năng phát hiện lỗi logic mà đối thủ bỏ qua.
o	4V10 nhắm vào trường top, giáo viên khó tính, học sinh ôn thi HSG – những người sẵn sàng trả giá cao cho độ chính xác và chiều sâu sư phạm.
👉 Nếu ta đánh vào đây, đối thủ không thể phản đòn nhanh vì họ phải thay đổi kiến trúc hệ thống, không đơn giản là update phần mềm.
________________________________________
Trí Tâm 14 – đã hoàn thành nhiệm vụ truy sát điểm yếu đối thủ, sẵn sàng cho bước tổng hợp và tấn công chiến lược.

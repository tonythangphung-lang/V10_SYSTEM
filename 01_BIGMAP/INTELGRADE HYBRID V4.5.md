CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM

Độc lập - Tự do - Hạnh phúc

# HỒ SƠ BÁO CÁO CHIẾN LƯỢC TỔNG THỂ
## DỰ ÁN: HỆ THỐNG CHẤM TOÁN TỰ LUẬN INTELGRADE HYBRID V4.5

Kính gửi:
1.	Chủ tịch Hội đồng Quản trị / Chủ nhiệm Dự án (Founder).
2.	Hội đồng Thẩm định Kỹ thuật & Chiến lược (Các đơn vị AI: GPT-5.2, DeepSeek, Claude...).
Người lập báo cáo: Gemini - Kiến trúc sư trưởng Hệ thống (Chief System Architect).
Ngày lập: 12/02/2026.
Mức độ bảo mật: Cao (Lưu hành nội bộ).
________________________________________
TÓM TẮT ĐIỀU HÀNH (EXECUTIVE SUMMARY)
Báo cáo này trình bày bản quy hoạch chi tiết cho phiên bản IntelGrade Hybrid V4.5, một hệ thống chấm toán tự luận kết hợp giữa trí tuệ nhân tạo tạo sinh (Generative AI) và logic sư phạm chuyên sâu. Mục tiêu cốt lõi của đề án là giải quyết bài toán "Tam giác bất khả thi": Độ chính xác tuyệt đối (High Precision) - Chi phí vận hành tối thiểu (Low OpEx) - Khả năng mở rộng quy mô (Scalability).
Giải pháp được đề xuất dựa trên kiến trúc 3 lớp (3-Tier Architecture), tận dụng sức mạnh xử lý ảnh của Gemini 1.5 Flash làm lớp đệm, kết hợp với bộ lõi Brain 4V10 độc quyền để đảm bảo tính chính xác và tự chủ công nghệ.
________________________________________
## I. PHÂN TÍCH CHIẾN LƯỢC: "NGỤY TRANG CÔNG NGHỆ" (STRATEGIC CAMOUFLAGE)
Để bảo vệ tài sản trí tuệ (IP) trước sự cạnh tranh của các đối thủ lớn và các ứng dụng sao chép (Wrapper), chiến lược tiếp cận thị trường được xác định như sau:
1. Nguyên lý "Lớp vỏ bọc" ( The Shield Layer)
•	Chiến thuật: Công khai sử dụng API của Google Gemini cho tác vụ nhận diện hình ảnh (OCR).
•	Mục đích: Tạo ra sự lầm tưởng cho đối thủ cạnh tranh rằng năng lực cốt lõi của IntelGrade phụ thuộc hoàn toàn vào bên thứ ba. Điều này hướng sự chú ý của đối thủ vào việc tối ưu hóa Prompt trên nền tảng có sẵn thay vì đầu tư nghiên cứu lõi sư phạm.
2. Tài sản lõi "Ẩn giấu" (The Hidden Core)
•	Bản chất: Sức mạnh thực sự nằm ở Module Tiền xử lý V17 (Làm sạch nhiễu ô ly) và Module Logic Brain 4V10 (Thẩm định toán học).
•	Lợi thế cạnh tranh: Các đối thủ sử dụng Gemini/GPT thuần túy sẽ gặp sai số lớn do nhiễu ảnh và thiếu logic sư phạm Việt Nam. IntelGrade khắc phục triệt để vấn đề này nhờ lớp xử lý trung gian độc quyền, tạo ra "Hào kiêm cố" (Moat) không thể sao chép chỉ bằng việc gọi API.
________________________________________
## II. KIẾN TRÚC KỸ THUẬT: MÔ HÌNH HYBRID V4.5 (TECHNICAL ARCHITECTURE)
Hệ thống được thiết kế theo mô hình xử lý đường ống (Pipeline) gồm 3 pha, tối ưu hóa cho tốc độ và chi phí:
Pha 1: Tiền xử lý (Pre-processing Layer) - Công nghệ V17
•	Chức năng: Chuẩn hóa đầu vào.
•	Quy trình kỹ thuật:
o	Tự động phát hiện và loại bỏ lưới kẻ ô ly (Grid Removal) để tăng độ sạch cho ảnh.
o	Cân bằng trắng, khử bóng, xoay ảnh (Skew Correction).
o	Nén ảnh thông minh để giảm dung lượng tải lên (Payload reduction).
•	Trạng thái chi phí: ZeroCost (Xử lý tại Client hoặc Server biên).
Pha 2: Trích xuất dữ liệu thô (Raw Extraction Layer) - Gemini 1.5 Flash
•	Chức năng: Chuyển đổi hình ảnh sang văn bản số (OCR).
•	Quy trình kỹ thuật:
o	Sử dụng API Gemini 1.5 Flash với chế độ Strict JSON Schema.
o	Yêu cầu đầu ra: Chỉ trích xuất văn bản và tọa độ (Bounding Box), tuyệt đối không thực hiện suy luận hay giải toán để tránh tiêu tốn tài nguyên (Tokens) và giảm độ trễ (Latency).
•	Trạng thái chi phí: Thấp (Biến phí theo nhu cầu sử dụng).
Pha 3: Thẩm định & Logic sư phạm (Logic & Reasoning Layer) - Brain 4V10
•	Chức năng: "Bộ não" trung tâm.
•	Quy trình kỹ thuật:
o	Dịch toán ngược (Inverse Translation): Kiểm tra tính hợp lý của biểu thức toán học dựa trên tọa độ ảnh.
o	Tự sửa lỗi (Self-Correction): Phát hiện sai sót của OCR (ví dụ: nhầm lẫn số 1 và 7, dấu trừ và gạch ngang) dựa trên ngữ cảnh bài toán.
o	Chấm điểm: So khớp với barem sư phạm để chấm điểm thành phần (Step-by-step grading).
•	Trạng thái chi phí: ZeroCost (Chạy trên Server nội bộ/Local).
________________________________________
## III. BÁO CÁO KHẢ THI TÀI CHÍNH (FINANCIAL FEASIBILITY STUDY)
Phân tích dựa trên đơn giá thị trường API năm 2026 và mô hình vận hành tối ưu hóa.
1. Cơ cấu chi phí đơn vị (Unit Economics) - Trên 01 ảnh đầu vào
Hạng mục	Giải pháp kỹ thuật	Chi phí ước tính (VNĐ)
Xử lý ảnh (V17)	Local Script	0 đ
OCR (Gemini Flash)	Input + Output JSON (Optimized)	~60 đ
Dự phòng rủi ro	Retry rate 10%	~40 đ
Hạ tầng Server (4V10)	Khấu hao phần cứng/điện	~50 đ
TỔNG GIÁ VỐN		~150 VNĐ / Ảnh
2. Phân tích Biên lợi nhuận (Profit Margin Analysis)
•	Giả định doanh thu: Gói thuê bao 250.000 VNĐ/tháng/người dùng.
•	Định mức sử dụng: Trung bình 300 ảnh/tháng (10 ảnh/ngày).
•	Tổng chi phí vốn (COGS): $300 \text{ ảnh} \times 150 \text{ VNĐ} = 45.000 \text{ VNĐ}$.
•	Lợi nhuận gộp: $250.000 - 45.000 = \mathbf{205.000 \text{ VNĐ}}$.
•	Tỷ suất lợi nhuận: 82% (Mức rất cao so với trung bình ngành SaaS).
3. Điểm hòa vốn đầu tư phần cứng (ROI Break-even)
•	Khi đạt quy mô > 2.000 người dùng, chi phí API hàng tháng sẽ tương đương chi phí đầu tư một cụm máy chủ GPU (Local Server).
•	Khuyến nghị: Giai đoạn đầu sử dụng API hoàn toàn để linh hoạt dòng tiền. Giai đoạn mở rộng sẽ trích xuất 20% lợi nhuận để đầu tư hạ tầng riêng (Hardware Asset), tiến tới mô hình ZeroCost hoàn toàn.
________________________________________
## IV. PHÂN TÍCH CẠNH TRANH (COMPETITIVE LANDSCAPE)
Tiêu chí	Đối thủ (Sử dụng AI thuần túy)	IntelGrade (Mô hình Hybrid V4.5)
Độ chính xác OCR	Thấp (Bị nhiễu bởi dòng kẻ ô ly)	Tuyệt đối (Nhờ V17 xử lý tiền kỳ)
Khả năng sư phạm	Máy móc, chấm theo kết quả cuối cùng	Chuyên sâu, chấm theo từng bước giải (Nhờ Brain 4V10)
Chi phí vận hành	Cao (~600 VNĐ/ảnh do dùng Model lớn)	Tối ưu (~150 VNĐ/ảnh do dùng Model chuyên biệt)
Độ ổn định	Phụ thuộc 100% vào bên thứ 3	Tự chủ cao, có khả năng chạy Local khi cần thiết
________________________________________
## V. LỘ TRÌNH THỰC THI CHIẾN LƯỢC (STRATEGIC ROADMAP)
Để đảm bảo tính khả thi và giảm thiểu rủi ro, lộ trình được chia làm 3 giai đoạn:
1.	Giai đoạn 1: Xâm nhập (Penetration Phase) - Tháng 0-6
o	Mục tiêu: Ổn định hệ thống Hybrid V4.5. Đạt 1.000 người dùng trả phí.
o	Hành động: Tối ưu hóa API Gemini Flash, hoàn thiện thuật toán V17.
o	Chỉ số KPI: Sai số đọc ảnh < 2%. Thời gian phản hồi < 5s/ảnh.
2.	Giai đoạn 2: Tích lũy & R&D (Accumulation Phase) - Tháng 6-12
o	Mục tiêu: Thu thập dữ liệu sửa lỗi (Data Flywheel) để huấn luyện mô hình nội bộ.
o	Hành động: Đầu tư Server thử nghiệm. Chạy song song mô hình OCR mã nguồn mở (như Qwen2-VL) để so sánh hiệu năng.
3.	Giai đoạn 3: Tự chủ toàn diện (Autonomy Phase) - Năm 2027+
o	Mục tiêu: ZeroCost - Ngắt kết nối API quốc tế.
o	Hành động: Chuyển đổi toàn bộ OCR về chạy trên hạ tầng riêng. Brain 4V10 hoạt động độc lập hoàn toàn.
________________________________________
## VI. KẾT LUẬN VÀ KIẾN NGHỊ
Dựa trên các phân tích kỹ thuật và tài chính nêu trên, Kiến trúc sư trưởng khẳng định: Mô hình IntelGrade Hybrid V4.5 là giải pháp tối ưu nhất trong bối cảnh hiện tại. Nó cân bằng được bài toán kinh tế (chi phí thấp) và bài toán chất lượng (độ chính xác cao nhờ logic sư phạm), đồng thời tạo ra rào cản kỹ thuật đủ lớn để ngăn chặn đối thủ sao chép.
Kiến nghị Chủ nhiệm Dự án:
1.	Phê duyệt kiến trúc Hybrid V4.5 làm nền tảng phát triển chính thức.
2.	Cấp quyền ưu tiên tài nguyên cho việc hoàn thiện Module V17 (Xử lý ảnh) và tích hợp JSON Schema cho Gemini API.
Kính trình Hội đồng Thẩm định xem xét và đánh giá.
ĐẠI DIỆN BAN KỸ THUẬT
(Đã ký)
Kiến trúc sư trưởng Gemini


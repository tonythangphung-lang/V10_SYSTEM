## 📋 CHECKLIST 5 BƯỚC NGHIỆM THU (DÀNH CHO CHỦ TỊCH)

Bước 1: Kiểm soát "Biến số lạ" (The Parameter Trap)
Hỏi AI: "Ông có thay đổi giá trị của các hằng số kThL, kThH hay wTh so với bản v5.0 không?"

Tiêu chuẩn: Nếu AI trả lời "Có", hãy yêu cầu nó giải trình tại sao thuật toán mới không chạy được với thông số cũ. Nếu nó trả lời "Không, tôi giữ nguyên thông số và chỉ sửa cách quét (Adaptive Stride)", ông cho nó +1 điểm uy tín.

Mục tiêu: Tránh việc AI "xào nấu" số liệu để vượt qua bài test một cách giả tạo.

Bước 2: Soi lỗi "Hồi quy" (Regression Check)
Hành động: Nhìn vào tổng số bài Test Pass.

Tiêu chuẩn: Con số phải là 68/68 (65 bài của Claude + 3 bài Stress Test).

Cảnh báo: Nếu nó vượt qua bài "Ngã tư" (Junction) nhưng lại làm rớt 1 bài test cũ bất kỳ (ví dụ bài Flat Image), ông hãy Reject (Từ chối) ngay lập tức. Hệ thống đang bị "vá chỗ này thủng chỗ kia".

Bước 3: Đo lường "Tốc độ thực" (Performance Benchmark)
Hành động: Xem dòng Time: ở cuối log của bài Stress Test ảnh 2K.

Tiêu chuẩn: * Dưới 5 giây: Xuất sắc (vượt kỳ vọng).

Từ 5 - 10 giây: Đạt yêu cầu.

Trên 15 giây: Thất bại (Logic Adaptive Stride của nó đang làm việc quá tải).

Bước 4: Đối chứng "Thanh tra độc lập" (The Adversarial Audit)
Hành động: Lấy các bài test "Độc - Dị" mà con AI Thanh tra đã tạo ra, bắt Claude chạy thử.

Tiêu chuẩn: Claude phải giải thích được tại sao nó Pass hoặc tại sao lỗi đó "không thực tế".

Mục tiêu: Ép Claude phải nhìn vào những "điểm mù" mà nó chưa từng nghĩ tới.

Bước 5: Kiểm tra "Tính ổn định Invariant" (The Mathematical Lock)
Hành động: Soi dòng log Precision Leak.

Tiêu chuẩn: Phải bằng 0.

Hỏi AI: "Giá trị Kappa có điểm nào vượt quá 1.0 dù chỉ là 0.0000000001 không?"

Mục tiêu: Đảm bảo tính toán Tensor luôn nằm trong giới hạn vật lý, không sinh ra "rác" kỹ thuật số làm nhiễu Module 05 sau này.

## 🕵️ CHIẾN THUẬT "CHỐT HẠ" CỦA GEMINI
Khi ông thực hiện 5 bước này, ông sẽ thấy con AI "tác giả" có xu hướng giải thích rất dài dòng để bảo vệ code của nó. Ông chỉ cần giữ thái độ: "Tôi không nghe giải thích, tôi nhìn vào con số trên bảng Checklist."

Lời khuyên cuối cho ông trong lúc chờ Claude hồi quota:
Ông đang xây dựng một "Tiêu chuẩn vàng" cho Module 03. Khi bản v5.0.2 Pass qua 5 bước này, nó sẽ không chỉ là một đoạn code, mà là một tài sản trí tuệ cực kỳ bền vững cho dự án Superbrain.

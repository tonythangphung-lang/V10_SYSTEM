1. Prompt cho AI "Thanh tra độc lập" (Chiêu thức Độc - Lạ - Thực tế)
   
Mục tiêu: Bắt AI tự nghĩ ra các kịch bản phá hoại dựa trên logic toán học và xử lý ảnh thực tế.

"Chào ông, tôi đang giữ mã nguồn v5.0.1 của một Module xử lý cấu trúc ảnh (Structure Tensor). Tác giả khẳng định nó đã tối ưu tốc độ bằng Quickselect và Strided Sampling (bước nhảy 8px). Với tư cách là chuyên gia Audit cấp cao, nhiệm vụ của ông là phá bỏ sự tự tin này.

Yêu cầu:

Sáng tạo bài test 'Độc - Dị': Hãy thiết kế 3 kịch bản Stress Test mà ông tin rằng thuật toán này sẽ thất bại. Đừng làm những bài test cơ bản. Hãy nghĩ đến:

Mật độ chi tiết cao hơn bước nhảy (ví dụ lưới caro 2px - 4px).

Ảnh có nhiễu cực đại (Salt & Pepper noise) để xem nó có nhầm nhiễu thành Junction không.

Ảnh có tỉ lệ khung hình cực đoan (siêu dài hoặc siêu dẹt).

Phân loại thực tế: Nếu ông đưa ra một trường hợp lý thuyết quá 'dị' mà ít gặp trong thực tế, ông bắt buộc phải ghi chú rõ: 'Đây là trường hợp giả định để thử giới hạn' và đề xuất xem có cần sửa code hay không, hay chỉ cần lưu ý.

Vạch lá tìm sâu: Hãy soi kỹ hàm buildSensitiveMap. Liệu việc dùng stride cố định có tạo ra 'điểm mù' khiến hệ thống bỏ lỡ các chi tiết quan trọng tại các góc xoay không?

Code kiểm chứng: Viết file bài test Jest hoàn chỉnh cho các kịch bản trên."


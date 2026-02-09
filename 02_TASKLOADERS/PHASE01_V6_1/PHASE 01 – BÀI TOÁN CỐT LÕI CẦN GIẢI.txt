🎯 PHASE 01 – BÀI TOÁN CỐT LÕI CẦN GIẢI
I. BẢN CHẤT BÀI TOÁN (AI PHẢI HIỂU ĐÚNG)
1️⃣ Phase 01 KHÔNG PHẢI

Không phải OCR hoàn chỉnh

Không phải hiểu toán

Không phải chấm bài

Không phải sửa bài cho đẹp

❌ Nếu AI đề xuất: “OCR mạnh hơn / model lớn hơn / đọc hiểu sâu hơn”
→ ĐI SAI BÀI TOÁN

2️⃣ Phase 01 LÀ GÌ

Phase 01 là tầng tiền xử lý & định tuyến ảnh bài làm, nhằm:

Giữ lại tối đa tín hiệu chữ viết của học sinh
trong điều kiện ảnh xấu, lưới dày, thu gom bị động,
và KHÔNG ĐƯỢC PHÁ HỎNG DỮ LIỆU.

3️⃣ Bài toán thực tế cần giải

Hệ thống nhận:

Hàng trăm ảnh rời

Không tên học sinh

Không thứ tự

Không bảo đảm chất lượng

Ảnh có lưới ô ly dày

Chữ viết tay thật (không chuẩn)

👉 Nhiệm vụ Phase 01:

Đánh giá tín hiệu ảnh

Giữ nguyên chữ viết

Quyết định: xử lý tiếp thế nào

Chuẩn bị dữ liệu cho các engine sau

II. CÁC BÀI TOÁN CỤ THỂ PHASE 01 PHẢI GIẢI
🧩 BÀI TOÁN A – ĐÁNH GIÁ TÍN HIỆU ẢNH (SIGNAL EVALUATION)

AI phải trả lời được:

Ảnh có chữ thật không?

Chữ còn có thể cứu không?

Lưới đang áp đảo chữ hay không?

Độ mờ / nghiêng / nhiễu đến mức nào?

➡️ Xuất chỉ số định lượng, không cảm tính.

🧩 BÀI TOÁN B – QUYẾT ĐỊNH TUYẾN XỬ LÝ (ROUTING)

Từ tín hiệu ảnh, Phase 01 phải chủ động chọn đường:

OCR đơn giản

Xử lý lưới (hole-punch / topology)

Bỏ OCR → đưa thẳng lên AI reasoning mạnh

❗ Phase 01 không cố xử lý ảnh quá sức mình

🧩 BÀI TOÁN C – PHÁ LƯỚI NHƯNG KHÔNG PHÁ CHỮ

Đây là điểm đột phá:

Làm mờ / phá liên thông lưới ô ly
NHƯNG không làm đứt nét chữ viết tay

Không được làm mất nét mảnh

Không được “đẹp ảnh” bằng hy sinh chữ

Không được biến đổi hình dạng chữ

👉 Đây là xử lý topology, không phải filter ảnh thông thường.

🧩 BÀI TOÁN D – GOM ẢNH BỊ ĐỘNG THEO HỌC SINH

Phase 01 phải xuất fingerprint cho mỗi ảnh:

Độ nghiêng chữ

Nhịp viết

Độ đậm mực

Khoảng cách chữ

Đặc trưng nét tay

➡️ Để hệ sau gom các ảnh cùng người viết,
KHÔNG cần tên – KHÔNG cần OCR chữ tên

🧩 BÀI TOÁN E – KHÔNG GIAN LẬN, KHÔNG ẢO

Phase 01 không được “tô hồng” dữ liệu:

Ảnh xấu → phải báo xấu

Không được cố OCR cho có kết quả

Không được “win giả” như Gemini

👉 Nếu không đủ tín hiệu → đánh UNCERTAIN

III. RÀNG BUỘC KỸ THUẬT (AI PHẢI TUÂN THỦ)
🔒 1️⃣ An toàn dữ liệu

Không phá chữ để cứu lưới

Không suy đoán nội dung

Không sửa hình dạng nét

🔒 2️⃣ Định lượng bắt buộc

Mọi quyết định phải dựa trên:

metric

ngưỡng

log được

❌ Không dùng từ: “có vẻ”, “có khả năng”, “probably”

🔒 3️⃣ Không phụ thuộc AI lớn

Phase 01:

chạy offline

deterministic

reproducible

IV. ĐẦU RA BẮT BUỘC CỦA PHASE 01

AI phải thiết kế sao cho Phase 01 xuất được:

- signal_metrics
- routing_decision
- risk_level
- writer_fingerprint
- debug_bundle (optional)

V. TÓM TẮT 1 CÂU (ĐỂ AI KHÁC KHẮC CỐT)

Phase 01 không đọc bài làm.
Phase 01 quyết định xem bài làm CÓ ĐÁNG ĐƯỢC ĐỌC hay không,
và phải bảo toàn chữ viết thật bằng mọi giá.

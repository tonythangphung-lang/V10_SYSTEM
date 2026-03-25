PROMPT CHO GEMINI – NHÓM VẬT LÝ TINH THỂ & MÔ HÌNH LÝ THUYẾT
BỐI CẢNH
Gemini có điểm mạnh về kiến thức vật lý, tinh thể học, nhiệt động học, và lý thuyết điều khiển.

Dự án DeltaEngine hiện có các module: GAP-01 (Surface), GAP-02 (Spectral), GAP-03 (Inclusion), GAP-04 (Adversarial Detector), GAP-05 (Cross-Modal Consistency).

Yếu điểm hiện tại:

Thiếu mô hình động lực học tăng trưởng tinh thể để phát hiện tinh thể giả mạo dựa trên các thông số quá trình (nhiệt độ, áp suất, gradient).
Chưa có cơ chế phát hiện tấn công dựa trên nhiễu loạn mạng tinh thể (lattice distortion attack).
Chưa tích hợp lý thuyết điều khiển tối ưu để xác định ngưỡng động (adaptive thresholds) dựa trên phân bố dữ liệu real-time.
Các constraint trong GAP-05 chủ yếu là rời rạc, chưa có mô hình liên tục dựa trên phương trình trạng thái.
HƯỚNG ĐÀO PHÁT MINH (CHỌN 1 TRONG 3)
Hướng 1: Mô hình Động lực học Tăng trưởng Tinh thể (Crystal Growth Dynamics)
Định lý nền tảng: Phương trình Burton-Cabrera-Frank (BCF, 1951) mô tả sự phát triển của các bậc thang nguyên tử trên bề mặt tinh thể. Ứng dụng: xác định tốc độ tăng trưởng và cơ chế (layer-by-layer hay spiral) từ ảnh hiển vi bề mặt.

Ứng dụng: Phát hiện kim cương tổng hợp có dấu hiệu tăng trưởng nhanh bất thường, không phù hợp với điều kiện tự nhiên.

Tính mới: Chưa có module nào trong gemological AI sử dụng BCF để phân tích bề mặt.

Hướng 2: Phát hiện Lattice Distortion Attack (Tấn công biến dạng mạng tinh thể)
Định lý nền tảng: Lý thuyết đàn hồi tinh thể (Hooke's law for crystals) và tensor ứng suất. Ảnh hưởng của ứng suất lên phổ Raman (peak shift, broadening).

Ứng dụng: Phát hiện tấn công vật lý làm biến dạng mạng tinh thể (nén, kéo, uốn) – một dạng tấn công mới chưa được xử lý trong GAP-04.

Tính mới: Chưa có hệ thống nào dùng tensor ứng suất để phát hiện tấn công trong gemology.

Hướng 3: Adaptive Threshold Control dựa trên Lý thuyết Điều khiển Tối ưu
Định lý nền tảng: LQR (Linear Quadratic Regulator) hoặc Kalman filter để ước lượng trạng thái và điều chỉnh ngưỡng động theo phân bố dữ liệu đầu vào.

Ứng dụng: Tự động điều chỉnh ngưỡng của Mahalanobis, S_phys, S_cross theo thời gian thực, dựa trên tỷ lệ false positive và false negative, thay vì ngưỡng tĩnh.

Tính mới: Thay thế ngưỡng tĩnh (χ²_0.999) bằng ngưỡng động thích ứng, tăng độ chính xác trong môi trường thay đổi.

QUY TRÌNH XOÁY TRÔN ỐC (3 VÒNG)
VÒNG 1 – PHÁT HIỆN
Chọn 1 hướng ở trên (ưu tiên Hướng 1 hoặc 2 vì tận dụng thế mạnh vật lý của Gemini).

Xây dựng proof-of-concept thô: viết script Python hoặc TypeScript mô phỏng ý tưởng, sử dụng dữ liệu giả lập từ các công thức vật lý.

Chứng minh tính khả thi: có thể phân biệt được genuine và attack dựa trên các chỉ số vật lý.

VÒNG 2 – TÔI LUYỆN
Chuyển đổi thành module TypeScript theo chuẩn DeltaEngine.

Tối ưu hóa: nếu có phương trình vi phân, rời rạc hóa thành công thức O(N). Dùng Float32Array, tránh new trong hot-path.

Tích hợp vào core engine: tạo file mới trong src/gap06/ hoặc mở rộng src/core/ nếu cần.

Viết unit test (≥20 test case) bao phủ các kịch bản vật lý.

VÒNG 3 – KIỂM ĐỊNH
Chạy benchmark với dữ liệu mô phỏng và dữ liệu thực (nếu có).

So sánh với baseline hiện tại (ví dụ: so với GAP-04 về độ phát hiện attack mới).

Ghi nhận kết quả: TPR, FPR, thời gian xử lý.

YÊU CẦU ĐẦU RA
Bạn phải xuất ra 3 file:

File code chính (.ts): Đặt tên src/gap06/<tên-module>.ts, tuân thủ WCS v4.0, 10 quy tắc code chết chóc.

File test (.test.ts): src/gap06/__tests__/<tên-module>.test.ts, ≥20 test case, coverage ≥90%.

File báo cáo (.md): docs/GAP-06_<tên-module>_invention.md, với cấu trúc 7 tầng lò luyện kim:

Tầng 1: Tính mới – So sánh với prior art.

Tầng 2: Tính đúng đắn – Chứng minh dựa trên định lý vật lý.

Tầng 3: Tính khả thi – Độ phức tạp O(N), memory.

Tầng 4: Zero‑cost – Không GPU, không thư viện ngoài.

Tầng 5: Tính bất biến – Ổn định với dữ liệu đầu vào.

Tầng 6: Tính thực tiễn – Giải quyết bài toán doanh nghiệp.

Tầng 7: Tính bảo vệ – Draft claim cho sáng chế.

QUY TẮC CODE "CHẾT CHÓC" (BẮT BUỘC)
Không any → Dùng unknown nếu không biết, phải có guard.

Không Math.pow → x*x.

Không new TypedArray trong hot‑path → Dùng pool.

Không for...of trong inner loops → Dùng for index.

Không if trong kernel → Branchless với Math.max/min.

Không === cho so sánh thời gian → Dùng timingSafeEqual.

Không separator '|' → Dùng '\x00'.

Không Math.random → Dùng seed từ SHA256.

Không enum → Dùng literal union + as const.

Không catch mà không rethrow → Log và rethrow.

LƯU Ý
Gemini được chọn vì khả năng hiểu sâu vật lý. Hãy tận dụng điều đó để giải thích rõ ràng cơ sở vật lý trong báo cáo.

Nếu gặp khó khăn với các phương trình vi phân, hãy sử dụng xấp xỉ rời rạc và kiểm tra tính ổn định.

Kết quả cuối cùng phải là vàng 10, có thể tích hợp ngay vào DeltaEngine.

Bắt đầu!

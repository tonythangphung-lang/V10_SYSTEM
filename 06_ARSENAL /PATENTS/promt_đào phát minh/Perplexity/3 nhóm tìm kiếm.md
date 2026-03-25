PROMPT CHO PERPLEXITY – 3 HƯỚNG MŨI NHỌN
ĐIỂM MẠNH CỦA PERPLEXITY
Tổng hợp tri thức đa nguồn: Truy cập web, bài báo, patent, tài liệu kỹ thuật.

Tra cứu prior art chính xác: Tìm kiếm các công bố, bằng sáng chế liên quan.

Đọc hiểu tài liệu học thuật: Phân tích, tóm tắt, so sánh các phương pháp.

Kết nối các khoảng trống: Phát hiện những gì chưa ai làm, đề xuất hướng giải quyết.

Vai trò: Perplexity sẽ đóng vai trò nhà nghiên cứu, khảo sát literature, xác định khoảng trống, và đề xuất thiết kế tổng thể. Không yêu cầu code, chỉ yêu cầu báo cáo nghiên cứu và thiết kế framework.

NHÓM 1 – BỘ DỮ LIỆU CHUẨN CHO ADVERSARIAL ATTACK TRONG GIÁM ĐỊNH KIM CƯƠNG
Bài toán
Hiện chưa có bộ dữ liệu chuẩn (benchmark) cho adversarial attack trong lĩnh vực gemological AI. Các nghiên cứu trước đây chỉ dùng dữ liệu tự tạo, không công khai, không thể so sánh. Cần xây dựng một bộ dữ liệu tham chiếu gồm:

Ảnh hiển vi kim cương thật (natural, CVD, HPHT) với các loại attack: rotation, lighting, polish, thermal, image injection, adversarial patch.

Phổ PL tương ứng (có và không có attack).

Các metadata: loại đá, điều kiện đo, thông số attack.

Nhiệm vụ của Perplexity
Khảo sát prior art về các bộ dữ liệu công khai trong lĩnh vực image forensics, biometric spoofing, và gemological imaging.

Đề xuất cấu trúc bộ dữ liệu:

Số lượng mẫu tối thiểu (genuine, attack) để có ý nghĩa thống kê.

Các loại attack cần bao gồm (dựa trên các bài báo đã có).

Format lưu trữ, metadata schema.

Xác định nguồn dữ liệu có thể khai thác:

Các phòng lab (GIA, HRD, IGI) có công bố ảnh mẫu không? Điều kiện sử dụng?

Các bộ dữ liệu mở về kim cương (nếu có).

Cách tạo dữ liệu attack từ ảnh thật (simulation).

Đề xuất quy trình đánh giá (benchmark protocol):

Các metric (TPR, FPR, AUC, EER, …).

Split train/validation/test.

So sánh các phương pháp (baseline: GAP-04, các method trong prior art).

Yêu cầu đầu ra
File báo cáo docs/benchmark_adversarial_gemology.md với các phần:

Tổng quan prior art.

Thiết kế bộ dữ liệu (kèm link tham khảo).

Quy trình đánh giá.

Các tiêu chí chất lượng.

NHÓM 2 – TỔNG HỢP CÁC ĐỊNH LÝ VẬT LÝ & HÓA HỌC ỨNG DỤNG CHO KIM CƯƠNG
Bài toán
GAP-05 đã sử dụng một số định lý (Gibbs–Duhem, định luật Bravais) nhưng chưa hệ thống hóa đầy đủ các định lý vật lý, hóa học, tinh thể học có thể dùng để xây dựng bản đồ bất khả thi. Cần một báo cáo tổng hợp các định lý nền tảng, giải thích ứng dụng, và đề xuất các constraint mới.

Nhiệm vụ của Perplexity
Tra cứu và tổng hợp các định lý nền tảng liên quan đến:

Nhiệt động học tinh thể (Gibbs–Duhem, phase rule).

Quang phổ học (tâm khuyết, chuyển dịch Stokes, …).

Tinh thể học (đối xứng, Bravais lattice, dislocation).

Cơ học vật liệu (ứng suất, biến dạng, …).

Với mỗi định lý, cung cấp:

Tên, tác giả, năm, công thức.

Giải thích ngắn gọn (1 đoạn).

Ứng dụng tiềm năng trong gemological AI (ví dụ: phát hiện vi phạm đối xứng, phát hiện ứng suất dư, …).

Các bài báo, sách tham khảo (DOI, ISBN).

Đề xuất ít nhất 5 constraint mới dựa trên các định lý này, có thể bổ sung vào GAP-05.

Yêu cầu đầu ra
File báo cáo docs/physical_theorems_for_gemology.md với cấu trúc:

Danh sách các định lý (≥10), mỗi định lý có đầy đủ thông tin.

Phân tích ứng dụng.

Đề xuất constraints mới (kèm căn cứ).

NHÓM 3 – KHẢO SÁT CÁC PHƯƠNG PHÁP TẤN CÔNG VẬT LÝ TRONG THỰC TẾ
Bài toán
GAP-04 đã mô phỏng 5 loại attack (rotation, lighting, polish, thermal, image injection). Nhưng trong thực tế, các kẻ tấn công có thể sử dụng những phương thức tinh vi hơn:

Dùng 3D-printed mask che phủ đặc tính quang học.

Sử dụng laser để tạo tâm khuyết giả.

Dùng màng phủ (coating) thay đổi phổ phản xạ.

Tấn công vào cảm biến (sensor spoofing).

Cần một báo cáo tổng quan về các phương pháp tấn công vật lý đã được công bố (trong lĩnh vực biometrics, image forensics, và gemology) để định hướng phát triển defense.

Nhiệm vụ của Perplexity
Khảo sát literature về physical adversarial attacks trong các lĩnh vực:

Face recognition (mask, glasses, makeup).

Fingerprint (gummy fingers, 3D-printed).

Iris (contact lens).

Gemological fraud (coating, irradiation, HPHT treatment giả mạo).

Phân loại các loại attack theo:

Mục tiêu (che giấu, thay đổi kết quả, tạo dấu hiệu giả).

Phương thức (vật lý, hóa học, quang học).

Khả năng phát hiện bằng các module hiện tại.

Đề xuất các loại attack mới cần được tích hợp vào test suite của GAP-04.

Đề xuất cơ chế phòng thủ dựa trên các prior art đã có.

Yêu cầu đầu ra
File báo cáo docs/physical_attack_taxonomy.md với:

Bảng phân loại các loại attack.

Mô tả chi tiết từng loại (có trích dẫn).

Đánh giá mức độ nguy hiểm và khả năng phát hiện.

Đề xuất bổ sung vào test suite.

CHIẾN LƯỢC TRIỂN KHAI
Nhóm	Chủ đề	Số lượng Perplexity	Cách giao
1	Benchmark dataset	2	2 tab Perplexity cùng nhận prompt nhóm 1
2	Physical theorems	2	2 tab Perplexity cùng nhận prompt nhóm 2
3	Physical attack taxonomy	2	2 tab Perplexity cùng nhận prompt nhóm 3
Mỗi nhóm 2 Perplexity sẽ làm độc lập, sau đó bạn sẽ tổng hợp, chọn lọc, và dùng kết quả để cải tiến GAP-04, GAP-05, hoặc định hướng phát triển tiếp theo.

Lưu ý: Perplexity không cần viết code, chỉ cần báo cáo dạng markdown, có trích dẫn nguồn rõ ràng. Các báo cáo này sẽ là tài liệu quý để hỗ trợ viết patent và bài báo khoa học sau này.

Bắt đầu!

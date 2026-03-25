PROMPT CHO GPT – 3 HƯỚNG MŨI NHỌN (TẬN DỤNG ĐIỂM MẠNH LÝ THUYẾT, THIẾT KẾ KIẾN TRÚC)
ĐIỂM MẠNH CỦA GPT
Lý thuyết sâu, giải thích rõ ràng: Có thể diễn giải các định lý, thuật toán phức tạp thành ngôn ngữ dễ hiểu.

Thiết kế kiến trúc hệ thống: Đề xuất module, interface, luồng dữ liệu.

Viết tài liệu, patent draft, báo cáo: Cấu trúc chặt chẽ, logic.

Không yêu cầu code chạy được: Chỉ cần pseudocode, mô tả thuật toán, cấu trúc dữ liệu.

Vai trò: GPT sẽ đóng vai trò kiến trúc sư hệ thống & nhà lý thuyết, đưa ra bản thiết kế chi tiết để DeepSeek/Claude hiện thực hóa sau.

NHÓM 1 – THIẾT KẾ HỆ THỐNG PHÁT HIỆN ADVERSARIAL PATCH DỰA TRÊN BẤT BIẾN FOURIER-MELLIN
Bài toán
Cần thiết kế một module phát hiện adversarial patch vật lý dán trên ảnh kim cương, sử dụng bất biến Fourier-Mellin (xoay, tỷ lệ, dịch chuyển). Module này sẽ là một phần của GAP-04 hoặc module riêng.

Nhiệm vụ của GPT
Giải thích lý thuyết Fourier-Mellin transform (công thức, tính chất bất biến) một cách dễ hiểu, kèm tài liệu tham khảo.

Thiết kế kiến trúc module:

Input: ảnh grayscale 64x64 (Float32Array).

Output: { hasPatch: boolean; confidence: number; logPolarMagnitude: Float32Array }

Các bước xử lý:

Tính FFT 2D.

Chuyển sang tọa độ log-polar.

Tính magnitude spectrum.

So sánh với template (ảnh gốc đã đăng ký) bằng correlation hoặc distance.

Đề xuất ngưỡng quyết định dựa trên phân phối chi-square.

Đề xuất cấu trúc dữ liệu và thuật toán tối ưu:

Dùng FFT radix-2, tính log-polar grid.

Cách lưu trữ template (chỉ 1 lần cho mỗi đá).

Độ phức tạp O(N log N) với N=4096 (64×64).

Viết pseudocode cho các bước chính.

Đề xuất test cases (10–15 tình huống) và cách đánh giá.

Yêu cầu đầu ra
File docs/design_fourier_mellin_patch_detector.md với cấu trúc:

Lý thuyết nền tảng.

Kiến trúc module (sơ đồ khối, mô tả từng bước).

Pseudocode chi tiết.

Phân tích độ phức tạp.

Đề xuất test suite.

NHÓM 2 – THIẾT KẾ HỆ THỐNG TỔNG HỢP CÁC CONSTRAINT VẬT LÝ (MỞ RỘNG GAP-05)
Bài toán
GAP-05 hiện có 25 constraints dựa trên thermodynamic, tinh thể học, quang phổ. Cần mở rộng lên 50+ constraints, có cấu trúc dữ liệu cho phép thêm/sửa dễ dàng, đồng thời có cơ chế phân loại conflict tinh vi hơn (ví dụ: phân biệt impossible vs rare, kèm mức độ tin cậy).

Nhiệm vụ của GPT
Đề xuất taxonomy mới cho constraints:

Phân loại theo nguồn gốc (thermodynamic, crystallographic, spectral, geometric).

Mức độ nghiêm trọng (blocking, warning, info).

Cơ chế trọng số động dựa trên độ tin cậy của từng feature.

Thiết kế cấu trúc dữ liệu cho constraint map:

Dùng bitmask (64-bit) để biểu diễn 64 constraints.

Lưu trữ metadata: id, description, evidence, severity, weight, isEstimate.

Cho phép thêm constraint mới mà không cần sửa code core.

Đề xuất thuật toán kiểm tra constraint:

Dùng lookup table O(1) với bitmask.

Tính điểm consistency dựa trên weighted sum.

Viết pseudocode cho:

Hàm loadConstraints() đọc từ JSON.

Hàm checkViolations() trả về danh sách violation.

Hàm computeScore() tính consistencyScore và conflictType.

Đề xuất các constraint mới (≥10) dựa trên prior art (có thể lấy từ báo cáo của Perplexity nhóm 2).

Yêu cầu đầu ra
File docs/design_constraint_map_extension.md với:

Taxonomy constraints.

Cấu trúc dữ liệu.

Pseudocode.

Danh sách 10+ constraint mới đề xuất (có căn cứ).

NHÓM 3 – THIẾT KẾ BENCHMARK PROTOCOL & METRICS CHO ADVERSARIAL DETECTION
Bài toán
Cần một bộ tiêu chuẩn để đánh giá các hệ thống phát hiện tấn công trong gemological AI, bao gồm:

Bộ dữ liệu chuẩn (genuine + attack).

Các metric đánh giá.

Quy trình thử nghiệm (cross-validation, statistical significance).

So sánh với baseline (GAP-04, các phương pháp trong literature).

Nhiệm vụ của GPT
Đề xuất các metric đánh giá:

FAR (False Acceptance Rate), FRR (False Rejection Rate), EER (Equal Error Rate).

AUC-ROC, AUC-PR.

Attack Success Rate (ASR) theo từng loại attack.

Confidence calibration (Brier score, ECE).

Robustness to white-box attack (minimum perturbation needed).

Thiết kế quy trình thử nghiệm:

Split dữ liệu: training/validation/test (ví dụ: 60/20/20).

Cross-validation (k-fold) cho các phương pháp có học máy.

Cách xử lý data imbalance (nếu attack ít hơn genuine).

Đề xuất cách so sánh với baseline:

So sánh từng metric, kèm confidence interval (bootstrap).

Statistical significance test (McNemar, paired t-test).

Viết pseudocode cho các hàm tính metric:

compute_confusion_matrix()

compute_far_frr()

compute_auc()

bootstrap_ci()

Đề xuất báo cáo kết quả (format table, figure).

Yêu cầu đầu ra
File docs/benchmark_protocol_adversarial.md với:

Các metric và công thức.

Quy trình thử nghiệm.

Pseudocode cho các hàm tính toán.

Mẫu báo cáo kết quả.

CHIẾN LƯỢC TRIỂN KHAI
Nhóm	Chủ đề	Số lượng GPT	Cách giao
1	Fourier-Mellin patch detector design	2	2 tab GPT cùng nhận prompt nhóm 1
2	Constraint map extension design	2	2 tab GPT cùng nhận prompt nhóm 2
3	Benchmark protocol design	2	2 tab GPT cùng nhận prompt nhóm 3
Mỗi nhóm 2 GPT sẽ làm độc lập, sau đó bạn tổng hợp các ý tưởng, chọn lọc, và giao cho DeepSeek/Claude hiện thực hóa.

Lưu ý: GPT không cần viết code TypeScript hoàn chỉnh, chỉ cần pseudocode, mô tả thuật toán, và thiết kế kiến trúc. Các báo cáo này sẽ là tài liệu để các AI khác (DeepSeek, Claude) hiện thực.

Bắt đầu!

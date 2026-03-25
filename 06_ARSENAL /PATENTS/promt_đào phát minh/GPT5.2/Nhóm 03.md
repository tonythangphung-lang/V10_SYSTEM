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

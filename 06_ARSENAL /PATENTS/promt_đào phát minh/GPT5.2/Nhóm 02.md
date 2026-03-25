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

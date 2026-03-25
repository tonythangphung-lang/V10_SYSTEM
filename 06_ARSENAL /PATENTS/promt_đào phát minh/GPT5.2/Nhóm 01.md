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


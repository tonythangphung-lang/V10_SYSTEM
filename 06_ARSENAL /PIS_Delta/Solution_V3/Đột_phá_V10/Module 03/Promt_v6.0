⚡ PHIÊN BẢN v6.0 – Bản đồ Kỳ dị & Hình học (6 tháng)
Mục tiêu: Cung cấp "Biển báo giao thông" cho Module 05 (phát hiện các điểm kỳ dị như core, delta).

Giao cho: Gemini (vì Gemini có khả năng phân tích toán học tốt và thực dụng)


Kính gửi cố vấn Gemini,

Sau thành công của v5.0, chúng ta tiếp tục nâng cấp Module 03 lên v6.0 với mục tiêu phát hiện các điểm kỳ dị (singular points) như core, delta trong trường orientation. Những điểm này là các "ngã tư" nét chữ, nơi cần được bảo vệ đặc biệt bởi Module 05 (Topology Guardian).

Nhiệm vụ của bạn là triển khai hai tính năng sau:

1. **Poincaré Singular Detector (GE-PSD)**:
   - **Mô tả:** Sử dụng chỉ số Poincaré (Poincaré index) để phát hiện các điểm kỳ dị trong orientation field. Chỉ số Poincaré được tính bằng cách lấy tích phân sự thay đổi góc dọc theo một đường cong kín (thường là vòng tròn bán kính nhỏ). Với ảnh rời rạc, ta có thể xấp xỉ bằng cách duyệt 8 lân cận và tính tổng chênh lệch góc (có tính modulo π).
   - **Công thức:** Với mỗi pixel, xét 8 lân cận (theo chiều kim đồng hồ). Tính góc θ_i tại mỗi pixel. Tính hiệu Δθ_i = θ_{i+1} - θ_i (chuẩn hóa về [-π/2, π/2] vì orientation π‑periodic). Tổng ΣΔθ_i / (2π) chính là chỉ số Poincaré. Nếu giá trị ≈ +1/2, đó là core; ≈ -1/2, đó là delta.
   - **Yêu cầu kỹ thuật:**
     - Tận dụng orientation field đã có (từ rotatedRegionDirection).
     - Xây dựng bảng tra cứu (LUT) cho chênh lệch góc để tăng tốc (có thể dùng 256×256 lookup, nhưng cần cân nhắc bộ nhớ). Hoặc dùng công thức trực tiếp.
     - Tạo map `singularMap` (Uint8Array) với các giá trị: 0 = không kỳ dị, 1 = core, 2 = delta.
     - Đảm bảo O(N) với N là số pixel.
   - **Kiểm thử:** Dùng ảnh synthetic có vân tay hoặc chữ viết tay với các điểm core/delta rõ ràng.

2. **Inverse Affine Fixed-Point**:
   - **Mô tả:** Tối ưu hóa vòng lặp xoay ảnh trong `rotateImageMath` bằng cách sử dụng số nguyên tĩnh (fixed-point) để tăng tốc. Thay vì dùng số thực cho mỗi pixel, ta có thể lượng tử hóa góc xoay và sử dụng bảng tra cứu (lookup table) cho các giá trị sin, cos với độ chính xác đủ dùng.
   - **Yêu cầu:** 
     - Tạo một bảng `sinTable` và `cosTable` có kích thước 1024 (hoặc 4096) cho một phần tư vòng tròn.
     - Sử dụng kỹ thuật fixed-point (ví dụ: nhân với 2^16 và dịch bit) để tính tọa độ xoay.
     - So sánh tốc độ với phiên bản hiện tại, đảm bảo độ chính xác < 0.01°.
     - Code TypeScript, không thư viện ngoài.

**Yêu cầu chung:**
- Tuân thủ zero‑cost, Float32, O(N).
- JSDoc, unit test, benchmark.
- Tích hợp vào `rotated_hybrid.ts` (hoặc tạo file riêng nếu cần).

Thời gian dự kiến: 4 ngày.

Trân trọng,
Điều phối viên Trí Tâm.

🚀 PHIÊN BẢN v5.0 – Nền tảng "Thấu thị" (3 tháng)
Mục tiêu: Cung cấp metadata cơ bản nhưng chính xác tuyệt đối.

Giao cho: Claude (vì Claude rất mạnh về toán học và tối ưu code)


Kính gửi cố vấn Claude,

Chúng ta đang bước vào giai đoạn phát triển tiếp theo của Module 03 (Integral Optimizer). Mục tiêu của phiên bản v5.0 là nâng cấp khả năng "thấu thị" của module, cung cấp các metadata chính xác hơn cho các module hạ nguồn (đặc biệt là Module 05).

Nhiệm vụ của bạn là triển khai hai tính năng sau:

1. **Multi-Scale Tensor Voting (GE-MSTV)**:
   - **Mô tả:** Tận dụng SAT (Summed Area Table) để tính orientation field tại ba tỷ lệ (cửa sổ 4x4, 8x8, 16x16) một cách O(1) mỗi pixel. Sau đó, kết hợp các tỷ lệ bằng trọng số coherence lũy thừa p (p=2) để tạo ra orientation field cuối cùng có độ chính xác cao, loại bỏ lỗi "mù hướng" ở nét chữ mảnh.
   - **Cơ sở toán học:** Gọi `mC_s`, `mS_s` là trung bình của cos2 và sin2 trong cửa sổ tỷ lệ s. Coherence `R_s = hypot(mC_s, mS_s)`. Trọng số `w_s = R_s^p`. Orientation tổng hợp:
     ```
     mC_final = Σ (w_s * mC_s) / Σ w_s
     mS_final = Σ (w_s * mS_s) / Σ w_s
     ```
   - **Yêu cầu kỹ thuật:**
     - Sử dụng `SummedAreaTable` hiện có (từ integral_hybrid.ts) để query nhanh.
     - Code TypeScript, Float32, O(N) (với N là số pixel), không dùng thư viện ngoài.
     - Viết unit test (Jest) với ảnh synthetic có nét mảnh (1 pixel) và nét đậm (5 pixel) để xác nhận độ chính xác.
     - Tích hợp vào `rotated_hybrid.ts` (có thể thêm một hàm mới `computeMultiScaleOrientation`).

2. **Coherence-Weighted Fusion** (đã nằm trong công thức trên, nhưng cần làm rõ):
   - Tham số p có thể điều chỉnh (mặc định 2). Đảm bảo tính ổn định số học (dùng EPS để tránh chia 0).

3. **Bản đồ Sensitive Map v1**:
   - **Mô tả:** Dựa trên năng lượng tensor (coherence * gradient magnitude), phân loại sơ bộ vùng văn bản và vùng nền. Cụ thể, tính `energy = R * (gx²+gy²)` và so sánh với ngưỡng động (ví dụ: percentile 80 của toàn ảnh). Pixel nào có energy cao hơn ngưỡng được đánh dấu là "có cấu trúc" (1), còn lại là nền (0).
   - **Yêu cầu:** Tạo một map Uint8Array có kích thước width×height, có thể thêm vào `RotatedIntegralSet` dưới dạng `sensitiveMapV1`.

**Yêu cầu chung:**
- Tuân thủ nguyên lý zero‑cost: Float32, O(N), không thư viện ngoài.
- Validation đầu vào đầy đủ, JSDoc chi tiết.
- Cung cấp benchmark so sánh thời gian xử lý trước và sau khi thêm tính năng (trên ảnh 4K).

Thời gian dự kiến: 3 ngày.

Trân trọng,
Điều phối viên Trí Tâm.


## PHẦN 2: BẢN ĐẶC TẢ KỸ THUẬT NÂNG CAO (Gửi kèm yêu cầu v5.0)
"Chào ông, đây là những lưu ý kỹ thuật sống còn để bản v5.2 (GE-MSTV) đạt chuẩn quân sự. Tôi yêu cầu ông phải thẩm thấu và triển khai đúng các logic toán học này vào trong code:
1. Tuyệt đối hóa Structure Tensor (Xóa sổ Precision Leak):
Bản cũ đã thất bại vì dùng Magnitude ($\sqrt{gx^2+gy^2}$) gây tích lũy sai số lên đến hàng triệu đơn vị.
•	Yêu cầu: Ông không được dùng hàm sqrt khi xây dựng SAT. Hãy tạo 3 mảng SAT riêng biệt: $S_{gx^2}, S_{gy^2}, S_{gxy}$.
•	Lợi ích: Mọi phép truy vấn vùng (Area Query) sẽ là các phép cộng/trừ số thực tuyến tính, đảm bảo Precision Leak $< 0.01$.
2. Giải quyết 'Tử huyệt' Junction (Ngã tư):
Lỗi lớn nhất của các phiên bản trước là nhận diện nhầm Ngã tư thành Đường thẳng (Ridge) do chỉ nhìn vào năng lượng.
•	Toán học áp dụng: Trong hàm regionEigenAnalysis, ông phải thực hiện Eigen-decomposition từ ma trận Tensor:
$$J = \begin{bmatrix} a & b \\ b & c \end{bmatrix} \text{ với } a=\sum gx^2, b=\sum gxy, c=\sum gy^2$$
•	Chốt chặn phân loại: * Tính Coherence ($\kappa$) từ các giá trị riêng ($\lambda_1, \lambda_2$).
o	Nếu $\lambda_1$ cao nhưng $\lambda_2$ cũng cao (dẫn đến $\kappa \approx 0$): Bắt buộc phải phân loại là Junction.
o	Nếu $\lambda_1$ cao và $\lambda_2 \approx 0$ ($\kappa \approx 1$): Mới được phân loại là Ridge.
3. Chiến thuật Adaptive Sampling (Diệt lỗi Aliasing):
Đừng dùng bước nhảy cố định (Fixed Stride) vì nó sẽ làm ông bị 'mù' trước các chi tiết nhỏ hơn bước nhảy.
•	Giải pháp: Hãy kết hợp Jittered Sampling (lắc lư vị trí lấy mẫu một cách ngẫu nhiên có kiểm soát) và Adaptive Stride. Nếu vùng ảnh có năng lượng cao (high energy), hãy tự động hạ Stride về 1 để quét chi tiết.
4. Multi-Scale Weighting (Trọng số lũy thừa p=2):
Khi thực hiện GE-MSTV ở 3 tỷ lệ (4, 8, 16), ông phải dùng $R_s^2$ để làm trọng số hòa trộn. Điều này giúp loại bỏ hoàn toàn hiện tượng 'mù hướng' ở các nét chữ thanh mảnh."



________________________________________
🕵️ CHIẾN THUẬT "DÀN TRẬN" CỦA ÔNG CHỦ TỊCH
Ông hãy gửi theo đúng thứ tự này cho con Claude mới:
1.	Tin nhắn 1: Gửi bản "Yêu cầu v5.0" (Bản có Multi-Scale GE-MSTV 4x4, 8x8, 16x16).
2.	Tin nhắn 2: Gửi bản "Đặc tả kỹ thuật nâng cao" (Phần tôi vừa viết ở trên).
3.	Tin nhắn 3: Gửi file code hiện tại của Claude cũ (v5.1) và bảo: "Đây là bản tham khảo về tốc độ, hãy dùng nó làm nền móng nhưng phải sửa lỗi toán học theo đặc tả ở trên".



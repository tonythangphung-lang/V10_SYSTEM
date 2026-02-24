Kính gửi [AI Name],

Chúng ta đang trong giai đoạn phát triển Module 05 (AdaptiveEraser) của DeltaEngine V3. Dưới đây là một ý tưởng đột phá đã được đánh giá là khả thi và nằm trong lộ trình phát triển từ v5 đến v10. Nhiệm vụ của bạn là triển khai ý tưởng này thành code hoàn chỉnh, kèm unit test, tích hợp vào `AdaptiveEraser.ts`, và viết báo cáo kỹ thuật.

## 1. THÔNG TIN CHUNG
- **Tên giải pháp:** [Tên ý tưởng, ví dụ: Angular Eraser (CL1)]
- **Module:** 05 – Soft Eraser
- **File đích:** `AdaptiveEraser.ts` (có thể tạo thêm file helper nếu cần)
- **Mục tiêu:** [Mô tả ngắn gọn mục tiêu của giải pháp]
- **Cơ sở toán học:** [Tóm tắt công thức, định lý liên quan]

## 2. YÊU CẦU CHI TIẾT

### 2.1. Tích hợp vào AdaptiveEraser
- Cập nhật interface `AdaptiveEraserOptions` để thêm option bật/tắt tính năng (ví dụ: `enableAngularEraser: boolean`, mặc định `false`).
- Trong phương thức `process()`, kiểm tra option và gọi các hàm helper tương ứng.
- Đảm bảo code vẫn giữ nguyên tính O(N), Float32, zero‑cost (không thư viện ngoài, không heap allocation trong hot path).
- Sử dụng các dữ liệu có sẵn từ Module 03 (orientation, coherence, sensitive map) thông qua `RotatedIntegralSet` hoặc các SAT tương ứng.

### 2.2. Phát triển thuật toán
- Mô tả các bước thuật toán chi tiết (có thể tham khảo mô tả trong ý tưởng gốc).
- Viết các hàm helper riêng (pure functions) để dễ test và tái sử dụng.
- Code mẫu phải kèm chú thích (JSDoc) đầy đủ.

### 2.3. Unit Test
- Tạo file test riêng, ví dụ: `[TênGiảiPháp].test.ts` (hoặc tích hợp vào `AdaptiveEraser.test.ts` nếu gọn).
- Test coverage mục tiêu >90%.
- Bao gồm:
  - Test các trường hợp cơ bản (ảnh synthetic với các đặc điểm rõ ràng).
  - Test các trường hợp biên (ảnh toàn trắng, toàn đen, grid rỗng, v.v.).
  - Test tính đúng đắn của công thức toán học.
  - Test hiệu năng (thời gian xử lý không tăng đột biến).

### 2.4. Tài liệu
- Cập nhật JSDoc cho các hàm mới.
- Viết một báo cáo ngắn (markdown) mô tả giải pháp, cách triển khai, kết quả test, và hướng dẫn sử dụng.

## 3. THÔNG TIN THAM KHẢO
- File `AdaptiveEraser.ts` hiện tại (phiên bản v4.0.0) có thể được cung cấp nếu cần.
- Các tài liệu liên quan đến ý tưởng (bài báo, công thức) sẽ được đính kèm.

## 4. THỜI GIAN
- Dự kiến hoàn thành: [số ngày] (tùy theo độ phức tạp).

---

Trân trọng,
Điều phối viên Trí Tâm.

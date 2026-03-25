# PROMPT CHO GEMINI – NHÓM A1: PHÁT HIỆN TẤN CÔNG KẾT HỢP ĐA PHƯƠNG THỨC

## Bối cảnh
DeltaEngine V15 có GAP-04 phát hiện 5 loại tấn công riêng lẻ (rotation, lighting, polish, thermal, image injection). Tuy nhiên, chưa có cơ chế phát hiện tấn công kết hợp nhiều phương thức đồng thời (ví dụ vừa rotation vừa lighting, hoặc kết hợp polish + thermal). Kẻ tấn công có thể phối hợp nhiều phương thức để che dấu dấu hiệu.

## Mục tiêu
Xây dựng framework lý thuyết (không code) phát hiện tấn công kết hợp đa phương thức, dựa trên:
- **Định lý xác suất kết hợp** (union bound, Bonferroni correction)
- **Lý thuyết phát hiện nhiễu** (Neyman-Pearson lemma)
- **Phân tích tương quan** giữa các dấu hiệu tấn công

## Đầu ra yêu cầu
1. **Báo cáo lý thuyết** (dạng markdown) gồm:
   - Định nghĩa bài toán tấn công kết hợp
   - Công thức xác suất phát hiện khi có nhiều phương thức
   - Thiết kế bộ phát hiện kết hợp (fusion rule)
   - Chứng minh giới hạn trên của xác suất bỏ sót (miss detection)
2. **Ước lượng hiệu năng** so với GAP-04 hiện tại (theo lý thuyết)
3. **Gợi ý triển khai** (không cần code, chỉ mô tả thuật toán)

## Tài nguyên tham khảo (có thể tự tìm thêm)
- Madry et al. 2018 – Robust optimization
- Carlini & Wagner 2017 – Adversarial examples detection
- Các bài báo về multi‑modal fusion trong adversarial defense

**Bắt đầu!**
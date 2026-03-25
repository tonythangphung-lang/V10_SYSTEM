# PROMPT CHO DEEPSEEK – NHÓM 5: TỐI ƯU HIỆU NĂNG GAP-04/05

## Bài toán
GAP-04 và GAP-05 hiện có độ phức tạp O(25) và O(25), nhưng vẫn còn nhiều vòng lặp và điều kiện rẽ nhánh có thể tối ưu. Mục tiêu: giảm thời gian xử lý xuống dưới 0.5ms/mẫu, loại bỏ hoàn toàn branch trong inner loops.

## Hướng tiếp cận
- Dùng bitmask để biểu diễn các constraint, kiểm tra bằng phép AND bit.
- Gom các constraint thành lookup table 64-bit để check nhanh.
- Sử dụng SIMD (nếu có) để tính Mahalanobis distance.

## Yêu cầu đầu ra
- File cập nhật `src/gap04/adversarial-detector.ts` (phiên bản tối ưu)
- File cập nhật `src/gap05/cross-modal-consistency.ts`
- Benchmark so sánh hiệu năng (trước/sau)
- Báo cáo tóm tắt `docs/GAP-06_performance_optimization.md`

**Bắt đầu!**
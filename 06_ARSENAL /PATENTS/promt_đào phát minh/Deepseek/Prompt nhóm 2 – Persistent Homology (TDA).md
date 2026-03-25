# PROMPT CHO DEEPSEEK – NHÓM 2: PERSISTENT HOMOLOGY (TDA)

## Bài toán
Phát hiện mâu thuẫn xuyên modal giữa ảnh hiển vi và phổ PL bằng cách so sánh cấu trúc topology (barcode) của hai modal. Giải pháp hiện tại (GAP-05) dùng constraints rời rạc, có thể bỏ sót các mâu thuẫn tinh vi.

## Định lý nền tảng
Persistent homology (Edelsbrunner 2002) – xây dựng barcode (khoảng thời gian tồn tại của các thành phần đồng điều) từ tập điểm. Barcode bất biến với biến dạng liên tục, phù hợp để so sánh topology.

## Quy trình xoáy trôn ốc
1. **Vòng 1:** Chuyển orientField (8x8 grid) thành tập điểm trong ℝ² (tọa độ ô + hướng). Tính persistent homology cho từng modal.
2. **Vòng 2:** Xây dựng barcode (persistence diagram) bằng thuật toán O(N³) cho N=64 → có thể tối ưu bằng cách dùng ripser hoặc tự implement. Tạo module `TopologicalConsistency` tính khoảng cách Wasserstein giữa hai barcode.
3. **Vòng 3:** Kiểm định với các mẫu genuine và attack (rotation, lighting). So sánh với GAP-05.

## Yêu cầu đầu ra
- File `src/gap06/topological-consistency.ts` (export `computePersistenceDiagram`, `wassersteinDistance`)
- File test `src/gap06/__tests__/topological-consistency.test.ts`
- File báo cáo `docs/GAP-06_topological_consistency.md`

## Quy tắc code chết chóc (như trên)

**Bắt đầu!**
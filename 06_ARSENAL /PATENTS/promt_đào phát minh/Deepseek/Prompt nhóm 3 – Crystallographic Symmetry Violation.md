# PROMPT CHO DEEPSEEK – NHÓM 3: CRYSTALLOGRAPHIC SYMMETRY VIOLATION

## Bài toán
Phân biệt kim cương tự nhiên (đối xứng bậc 4) và tổng hợp (CVD, HPHT) dựa trên vi phạm đối xứng tinh thể trong orientField. Hiện tại chỉ dùng sector angle, chưa kiểm tra tính đối xứng tổng thể.

## Định lý nền tảng
Định luật Bravais (1848) – 14 mạng tinh thể với các nhóm đối xứng. Kim cương (cubic) có đối xứng bậc 4 (xoay 90°). CVD và HPHT có thể vi phạm đối xứng này.

## Quy trình xoáy trôn ốc
1. **Vòng 1:** Tính autocorrelation của orientField (8x8) theo các góc xoay 0°, 90°, 180°, 270°. So sánh độ tương quan.
2. **Vòng 2:** Xây dựng độ đo symmetryScore = 1 - max(autocorr(90°), autocorr(270°)). Tối ưu bằng FFT để tính autocorrelation nhanh O(N log N).
3. **Vòng 3:** Kiểm định trên 1000 mẫu mô phỏng (natural, CVD, HPHT). Đo độ phân biệt.

## Yêu cầu đầu ra
- File `src/gap06/symmetry-violation-detector.ts`
- File test `src/gap06/__tests__/symmetry-violation-detector.test.ts`
- File báo cáo `docs/GAP-06_symmetry_violation.md`

**Bắt đầu!**
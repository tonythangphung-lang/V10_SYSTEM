# PROMPT CHO DEEPSEEK – NHÓM 4: THERMODYNAMIC GRADIENT DETECTION

## Bài toán
Phát hiện sự bất thường trong gradient nitrogen và carbon trong kim cương tổng hợp (CVD, HPHT) dựa trên phương trình Gibbs-Duhem. Hiện tại GAP-05 có một vài constraint liên quan, nhưng chưa có module riêng định lượng mức độ vi phạm.

## Định lý nền tảng
Phương trình Gibbs-Duhem (1876): Σ n_i dμ_i = -S dT + V dp. Ứng dụng: trong quá trình tăng trưởng, gradient thành phần phải tuân theo quan hệ nhiệt động.

## Quy trình xoáy trôn ốc
1. **Vòng 1:** Dùng orientField (từ surface) và spectral (nitrogen conc, SiV) để tính gradient theo không gian (2D). Xây dựng vector gradient.
2. **Vòng 2:** Tính độ phù hợp với Gibbs-Duhem: so sánh gradient thực tế với gradient lý thuyết (từ mô hình). Xây dựng score violation.
3. **Vòng 3:** Kiểm định trên các mẫu CVD có gradient nhân tạo (attack nhiệt).

## Yêu cầu đầu ra
- File `src/gap06/thermodynamic-gradient.ts`
- File test `src/gap06/__tests__/thermodynamic-gradient.test.ts`
- File báo cáo `docs/GAP-06_thermodynamic_gradient.md`

**Bắt đầu!**
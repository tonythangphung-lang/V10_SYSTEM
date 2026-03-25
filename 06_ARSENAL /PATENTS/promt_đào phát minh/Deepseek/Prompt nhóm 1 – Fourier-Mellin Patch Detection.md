# PROMPT CHO DEEPSEEK – NHÓM 1: FOURIER-MELLIN PATCH DETECTION

## Bài toán
Phát hiện adversarial patch vật lý (dán lên ảnh kim cương) mà không cần biết trước vị trí, kích thước, góc xoay. Các giải pháp hiện tại (GAP-04) chỉ phát hiện rotation, lighting, polish, thermal, image injection – chưa có cơ chế phát hiện patch.

## Định lý nền tảng
Fourier-Mellin Transform (FMT) – bất biến với xoay, tỷ lệ, dịch chuyển. Dùng magnitude spectrum của FMT để so sánh ảnh gốc và ảnh bị tấn công; nếu patch tồn tại, sẽ có sự khác biệt ở vùng tần số.

## Quy trình xoáy trôn ốc
1. **Vòng 1:** Xây dựng proof-of-concept với ảnh 64x64, tính FMT bằng FFT, so sánh log-polar magnitude.
2. **Vòng 2:** Tối ưu hóa: dùng FFTW (hoặc tự implement FFT với O(N log N) bằng radix-2), rời rạc hóa log-polar grid, tính chi phí O(N log N). Tích hợp vào module mới `FourierMellinPatchDetector`.
3. **Vòng 3:** Kiểm định: tạo 100 ảnh genuine, 100 ảnh có patch (dán ở vị trí, góc, tỷ lệ khác nhau). Đo TPR/FPR. So sánh với baseline GAP-04.

## Yêu cầu đầu ra
- File `src/gap06/fourier-mellin-patch-detector.ts` (export class `FourierMellinPatchDetector` với method `detectPatch(image: Float32Array): { hasPatch: boolean; confidence: number; logPolarMagnitude: Float32Array }`)
- File test `src/gap06/__tests__/fourier-mellin-patch-detector.test.ts` (≥20 test case)
- File báo cáo `docs/GAP-06_fourier_mellin_invention.md` (7 tầng lò luyện kim)

## Quy tắc code chết chóc (áp dụng)
- Không `any`, dùng `unknown` + guard.
- Không `Math.pow`, dùng `x*x`.
- Không `new TypedArray` trong hot-path, dùng pool (nếu cần).
- Vòng lặp dùng `for` index, không `for...of`.
- Branchless tối đa (dùng `Math.max/min`).
- Không `===` cho so sánh thời gian.
- Không dùng `|` làm separator.
- Không `Math.random` cho fingerprint, dùng seed từ SHA256.
- Không `enum`, dùng literal union.
- `catch` phải rethrow sau log.

**Bắt đầu!**
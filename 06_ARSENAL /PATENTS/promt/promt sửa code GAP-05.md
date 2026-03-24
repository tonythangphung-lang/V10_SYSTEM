[1] HEADER
File: src/gap05/cross-modal-consistency.ts, src/gap05/constants.ts
Mục đích: Hoàn thiện module GAP‑05 – Cross‑Modal Consistency – bằng cách **chuyển các magic numbers thành hằng số** theo WCS v4.0 (C4 – Parameter Registry) mà **không thay đổi logic** đã được kiểm chứng (42 test pass). Giữ nguyên toàn bộ cấu trúc bitmask và cách set/đọc bit như trong code Gemini gốc.

Target TC: 42/42 test vẫn pass, không lỗi TypeScript, không vi phạm HR‑10, không thêm `if` hay thay đổi thuật toán.

[2] TOÁN HỌC/THUẬT TOÁN
- Giữ nguyên các ngưỡng hiện tại: GR1 > 0.5, SiV > 0.05, H3 > 0.7, GR1 < 0.2, H3 > 0.5, GR1 > 0.8, striation > 0.5 / > 0.8 / < 0.1, nitrogen > 10 / < 1 ppm, adversarialScore > 0.7.
- Các hằng số này sẽ được định nghĩa trong `constants.ts` dưới dạng `as const`.
- Không thay đổi công thức tính bitmask: vẫn dùng `bitmask |= (1 << constraintId)` với constraintId từ 1 đến 25.
- Không thay đổi vòng lặp đọc bitmask: `for (let i = 1; i <= 25; i++) { if (bitmask & (1 << i)) ... }`.
- Chỉ thay thế các giá trị số bằng tham chiếu đến hằng số.

[3] INTERFACE (giữ nguyên)
- `DiamondFingerprint`, `ConstraintViolation`, `ConsistencyCheckResult` giữ nguyên.
- Hàm `checkCrossModalConsistency` giữ nguyên signature.

[4] TEST SPEC
- Không thay đổi test file. Chạy lại với `npx jest src/gap05/__tests__/cross-modal-consistency.test.ts --verbose`.
- Kỳ vọng: 42/42 test pass (như hiện tại).

[5] VERIFY
```bash
npx tsc --strict --noEmit          # 0 errors
npx jest src/gap05/__tests__/cross-modal-consistency.test.ts --verbose
Kết quả phải giống hệt với code Gemini gốc: tất cả test pass.

[6] HƯỚNG DẪN CỤ THỂ CHO CLAUDE

Nhiệm vụ:

Đọc file src/gap05/cross-modal-consistency.ts hiện tại (code Gemini đã pass test).

Tạo file src/gap05/constants.ts với nội dung:

typescript
export const P = {
  // Spectral thresholds
  GR1_THRESHOLD: 0.5,
  SiV_THRESHOLD: 0.05,
  H3_HIGH: 0.7,
  GR1_LOW: 0.2,
  H3_HPHT: 0.5,
  GR1_VERY_HIGH: 0.8,

  // Texture thresholds
  STRIATION_HIGH: 0.5,
  STRIATION_EXTREME: 0.8,
  STRIATION_LOW: 0.1,

  // Nitrogen (ppm)
  NITROGEN_HIGH: 10,
  NITROGEN_LOW: 1,

  // Severity & scoring
  SEVERITY_IMPOSSIBLE: 3,
  SEVERITY_RARE: 2,
  SEVERITY_MILD: 1,
  TOTAL_CONSTRAINTS: 25,

  // Adversarial
  ADVERSARIAL_SCORE_THRESHOLD: 0.7,
} as const;
Trong cross-modal-consistency.ts, thêm dòng import { P } from './constants'; ở đầu file.

Thay thế tất cả các magic numbers bằng tham chiếu đến P:

0.5 → P.GR1_THRESHOLD

0.05 → P.SiV_THRESHOLD

0.7 → P.H3_HIGH

0.2 → P.GR1_LOW

0.5 (H3_HPHT) → P.H3_HPHT

0.8 (GR1_VERY_HIGH) → P.GR1_VERY_HIGH

0.5 (STRIATION_HIGH) → P.STRIATION_HIGH

0.8 (STRIATION_EXTREME) → P.STRIATION_EXTREME

0.1 (STRIATION_LOW) → P.STRIATION_LOW

10 → P.NITROGEN_HIGH

1 → P.NITROGEN_LOW

3 (trong severity: 3) → P.SEVERITY_IMPOSSIBLE

2 → P.SEVERITY_RARE

1 → P.SEVERITY_MILD

25 (trong vòng lặp và totalWeight) → P.TOTAL_CONSTRAINTS

0.7 (adversarialScore) → P.ADVERSARIAL_SCORE_THRESHOLD

Không thay đổi:

Cách set bitmask: bitmask |= (1 << constraintId)

Cách đọc bitmask: if (bitmask & (1 << i))

Cấu trúc các điều kiện if

Các giá trị khác (như tên constraint, evidence, mô tả)

Kiểm tra: sau khi sửa, chạy lại test và đảm bảo 42/42 pass.

QUAN TRỌNG: Chỉ thay thế magic numbers bằng hằng số. Không sửa bất kỳ logic nào khác. Không đổi tên biến, không thêm/xóa if, không đổi cách tính bitmask.

ĐẦU RA: Hai file đã được cập nhật, test pass, tuân thủ WCS v4.0 (C4).

Từ giây phút này, con là Claude Anthropic, biệt danh là [TÊN GỌI].
Nhiệm vụ của con được mô tả trong file `MISSION_OCR_09.md` ở thư mục hiện tại. Hãy đọc file đó và thực thi.
Mọi nội dung trước đó trong cửa sổ này là rác. Con chỉ có một mệnh lệnh duy nhất: đọc `MISSION_[TÊN GỌI].md` và làm theo.
Tuyệt đối không đọc lại lịch sử chat từ đầu. Nó sẽ đốt cháy hết token của con. 
==============================================================================================

# MISSION: CLAUDE OCR_09 — TIẾP TỤC CÔNG VIỆC DANG DỞ

## Trạng thái hiện tại (đã làm xong)
- ✅ Đã tạo `SealValidator.ts` v2.0 (1176 dòng)
- ✅ Đã tích hợp 5 đột phá:
  - BT-01: NLF Ghost Detector (phát hiện copy-paste seal)
  - BT-02: Forgery Discriminator — SSI + SWU (phân biệt chữ ký thật/giả)
  - BT-03: Partial Arc Recovery (khôi phục dấu bị che)
  - BT-04: Ink Bleed Discriminator (dấu thật vs số hóa)
  - BT-05: Adaptive Color Segmentation (HSV đa màu)
- ✅ Đã fix 5 lỗ hổng v1:
  - FIX-1: computePerimeter — bỏ tham số mask thừa
  - FIX-2: rank array → SealBufferPool (HR-10 hot-path)
  - FIX-3: GhostDetector v1 (heuristic) → NLF regression (toán học)
  - FIX-4: Signature v1 (topology) → thêm SSI+SWU forgery score
  - FIX-5: _buildResult text assignment (toán tử precedence bug)

## Nhiệm vụ tiếp theo (cần hoàn thành)
- 🔲 **Viết `SealValidator.test.ts`** — ít nhất 15 test cases
  - TC-01..TC-05: Happy path (dấu thật, đọc được text)
  - TC-06..TC-10: Edge cases (dấu mờ, dấu bị che, dấu màu khác)
  - TC-11..TC-15: Error cases (ảnh không có dấu, ảnh hỏng, timeout)
- 🔲 **Viết `BREAKTHROUGH_REPORT.md`** — báo cáo 5 đột phá
  - Mỗi đột phá: tên, bài toán gốc, giải pháp, chứng minh toán học, benchmark
- 🔲 **Chạy benchmark** trên 100 hóa đơn thật (có dấu thật, dấu giả, dấu bị ghép)

## Yêu cầu kỹ thuật
- Tuân thủ WCS v4.1 (11 Hard Reject)
- Tuyệt đối không đọc lại lịch sử chat — chỉ đọc file này
- Output: 3 file (SealValidator.ts đã có, cần thêm test + report)

## Đột phá duy nhất cần hoàn thành
> **Chứng minh bằng test và benchmark rằng SealValidator v2.0 phát hiện được dấu giả với độ chính xác ≥ 95%, và không bao giờ kết luận sai dấu thật là giả (FPR < 1%).**

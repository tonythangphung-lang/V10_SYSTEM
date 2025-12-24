# BRIEF TO TRÍ TÂM V15 — PHASE01 THỰC TẾ & HƯỚNG MỚI (HOLE PUNCH)

## 1) Tình hình thực tế
- Root cause đã xác nhận: OCR chết vì giấy ô ly (grid lấn chữ) => OCR rỗng/sai dấu/sai số => pipeline sập.
- Đã thử ~40 phương án (gridkill/inpaint/CLAHE/FFT/dense gate/signal gate, nhiều engine KMD).
- Kết quả tốt nhất hiện tại:
  - Grok KMD V4: PASS Tầng A = 7/16, nhưng Tầng B (valid_equations + consistency) fail hết.
  - GPT tốt nhất V7: PASS Tầng A = 5/16, Tầng B fail.
  - Gemini nhiều bản “WINNER” nhưng là do hạ tiêu chí / không check consistency => không được tính đạt.

## 2) DoD mới (2 tầng) — mục tiêu để bước sau chấm bài
Tầng A: routing/tiền xử lý (đủ để thử OCR, không kết luận chấm).
Tầng B: khóa gian lận:
- PASS_HARD: ocr_conf≥0.22 + digits≥8 + ops≥3 + valid_equations≥3 + consistency(LHS=RHS)
- PASS_SOFT: ocr_conf≥0.12 + digits≥8 + ops≥3 + valid_equations≥1 + consistency

## 3) Nhánh ánh sáng (chỉ 1 ảnh)
- Học sinh chỉ gửi 1 ảnh. A/B analyzer cho thấy flash tăng sharpness nhưng tăng glare, giảm ink-bg gap.
- Dùng LIGHT_GATE để routing: OK / GLARE_RISK / LOW_CONTRAST / GRID_HEAVY.

## 4) Hướng đột phá đề xuất: PHASE 1.5 “HOLE PUNCH”
Ý tưởng: tách chữ khỏi grid bằng tín hiệu hình học/độ dày nét (stroke width) + line filtering.
Mục tiêu: tạo INK_PROTECT_MASK chắc, GRID_MASK sạch, rồi remove+inpaint mà không ăn chữ.

## 5) Nhiệm vụ Trí Tâm V15
1) Thiết kế & thi công PHASE01_5_HOLE_PUNCH_GRID_SEPARATION (spec + code v1).
2) Xuất debug bundle (ink_mask/grid_mask/protect_mask/inpainted + metrics).
3) Đưa vào routing tổng thể: LIGHT_GATE -> (HOLE_PUNCH | PHASE1 | 4V10).
4) Báo cáo theo template DoD, cấm phán cảm giác “đạt/chưa đạt”.

## 6) Deliverables
- phase01_5_hole_punch.py
- main_debug_hole_punch_v1.py
- report.md theo template

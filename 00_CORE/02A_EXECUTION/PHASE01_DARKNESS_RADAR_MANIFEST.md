# PHASE01_DARKNESS_RADAR_MANIFEST
## (Hiến pháp “Radar bóng tối” – bất biến vận hành của Phase 1)

Version: 1.0  
Status: LOCKED (Non-negotiable)  
Owner: Thầy Phùng Quyết Thắng  
Scope: Phase 1 (V6.1+)  
Applies-to: All environments (dev/staging/prod)

---

## 0) MỤC ĐÍCH TỒN TẠI

Darkness Radar tồn tại để bảo vệ 3 thứ:
1) **Uy tín**: không chấm liều trên ảnh/bài mơ hồ
2) **Zero Cost đúng nghĩa**: không đốt 4V10/human vào đại trà vì Phase 1 “cố đoán”
3) **Đạo đức V10**: không tạo ảo tưởng hiểu bài cho học sinh

> Phase 1 không được phép “thắng bằng đoán”.  
> Phase 1 chỉ thắng bằng **đúng – hoặc dừng**.

---

## 1) NGUYÊN TẮC BẤT BIẾN (ABSOLUTE INVARIANTS)

### I1. “THẤY TỐI” → DỪNG, KHÔNG ĐOÁN
Nếu Darkness Radar kích hoạt mức rủi ro cao (xem mục 3), Phase 1 **bắt buộc** trả:
- `judgement_state = UNCERTAIN` hoặc `REJECT`  
tùy quy tắc trong `PHASE01_JUDGEMENT_POLICY.md`.

### I2. KHÔNG GIẢM ĐỘ NHẠY ĐỂ ĐẸP KPI
Không được phép:
- hạ ngưỡng để tăng tỉ lệ OK
- “ép OK” bằng heuristics
- che cờ để giảm UNCERTAIN/REJECT

### I3. DARKNESS RADAR KHÔNG ĐƯỢC SỬA TÙY TIỆN
- Không thêm/bớt cờ
- Không đổi định nghĩa cờ
- Không đổi cách chấm điểm rủi ro
Nếu muốn thay đổi: **cần quyết định của thầy** + ghi version bump.

---

## 2) ĐỊNH NGHĨA CHUNG

- **Darkness Signal (cờ tối)**: dấu hiệu làm tăng xác suất sai nghiêm trọng hoặc sai sư phạm
- **Silent error**: hệ thống chấm “tưởng đúng” nhưng thực tế sai logic/sai ngữ nghĩa
- **Near-correct risk**: bài làm gần đúng nhưng sai một bước gốc
- **Pedagogy risk**: sai chuẩn trình bày/chuẩn lớp khiến giáo viên không chấp nhận

Darkness Radar không nhằm “làm khó”, mà nhằm:
> Chặn **sai nghiêm trọng** trước khi xảy ra.

---

## 3) 6 CỜ TỐI CHUẨN (CANONICAL 6 FLAGS)

> Lưu ý: danh sách này là “bản chuẩn”.  
> Mỗi flag phải được log rõ trong output để audit.

### F1) LOW_QUALITY_IMAGE
Kích hoạt khi ảnh có dấu hiệu:
- mờ nặng, out-of-focus
- thiếu vùng quan trọng (crop cắt mất)
- độ tương phản quá thấp
- bị bóng/loá che chữ

Hậu quả nếu chấm: OCR sai nền, sai symbol, sai cấu trúc → silent error.

---

### F2) LOW_OCR_CONFIDENCE
Kích hoạt khi confidence OCR thấp theo ngưỡng vận hành (ví dụ <0.80, tuỳ config prod).
Bao gồm:
- ký tự/chuỗi quan trọng (dấu âm, ngoặc, phân số, mũ, căn)
- token then chốt (dấu “=”, “⇒”, “∈”, “≠”, dấu phẩy điều kiện)

Hậu quả: sai ký hiệu nhỏ → sai toàn bài.

---

### F3) SYMBOL_CONFLICT_OR_LOSS
Kích hoạt khi phát hiện:
- xung đột ký hiệu (ví dụ “-” vs “–”, “1” vs “l”, “0” vs “O”)
- mất ký hiệu (ngoặc, dấu âm, dấu mũ, căn)
- thay thế ký hiệu sang loại khác (∈/ε, Δ/A, ≤/<)

Hậu quả: bài nhìn “có vẻ đúng” nhưng ngữ nghĩa đã đổi.

---

### F4) STRUCTURE_BREAK_OR_LINE_GHOST
Kích hoạt khi cấu trúc bài làm bị hỏng:
- dòng ảo / merge sai dòng
- mất thứ tự bước
- bảng/biểu thức bị tách sai làm mất quan hệ
- hình học bị cắt: thiếu hình, thiếu giả thiết

Hậu quả: Phase 1 không còn “bản đồ logic” để chấm.

---

### F5) NEAR_CORRECT_TRAP
Kích hoạt khi bài có tín hiệu:
- nhiều bước, gần hoàn chỉnh
- có 1–2 chỗ nghi sai bản chất (nhảy bước, suy luận thiếu điều kiện)
- kết quả cuối có vẻ hợp lý nhưng đường đi đáng ngờ

Hậu quả: đối thủ thường “cho đúng”; ta **không được phép**.

---

### F6) PEDAGOGY_VIOLATION_RISK
Kích hoạt khi phát hiện:
- phương pháp không phù hợp cấp lớp/chuẩn VN
- trình bày thiếu điều kiện bắt buộc
- kết luận không tương ứng với lập luận
- thiếu “điều kiện xác định”, thiếu “đk” trong dạng bài yêu cầu

Hậu quả: giáo viên không chấp nhận; học sinh học sai chuẩn.

---

## 4) CHẤM ĐIỂM RỦI RO (RISK SCORE MODEL) – ĐƠN GIẢN, ỔN ĐỊNH

Để tránh “công thức phức tạp khó bảo trì”, Phase 1 dùng mô hình điểm rủi ro tối giản:

- Mỗi flag được gán **weight**: {1, 2, 3}
  - 3: cực nguy hiểm (F1, F3, F4)
  - 2: nguy hiểm (F2, F5)
  - 1: sư phạm/ràng buộc (F6) *nhưng có thể nâng theo môn/grade*

- `risk_score = sum(weights of active flags)`

Ngưỡng mặc định (prod, có thể cấu hình nhưng phải log):
- `risk_score >= 5` → **REJECT**
- `risk_score in [3,4]` → **UNCERTAIN**
- `risk_score in [1,2]` → cho phép tiếp tục nhưng phải bật “Invariant Check”
- `risk_score = 0` → OK pipeline

> Không được phép giảm ngưỡng chỉ để tăng OK.

---

## 5) QUYỀN NĂNG DUY NHẤT CỦA RADAR: “CẮT QUYỀN CHẤM”

Darkness Radar **không sửa bài**.  
Darkness Radar **không đoán**.  
Darkness Radar chỉ làm 1 việc:
> Tước quyền Phase 1 khi thấy nguy cơ.

---

## 6) LOG & AUDIT (BẮT BUỘC)

Mỗi output Phase 1 phải có:

```json
"darkness": {
  "active_flags": ["F1_LOW_QUALITY_IMAGE", "F3_SYMBOL_CONFLICT_OR_LOSS"],
  "risk_score": 6,
  "notes": ["cropped equation area", "minus sign ambiguous near exponent"]
}
```
Không có log = không được lên production.

## 7) CƠ CHẾ “KHÔNG LÁCH” (ANTI-GAMING)

Cấm:

override flags thủ công trong prod

“auto-clear” flags để giảm UNCERTAIN

tắt log để giảm audit

Nếu cần override: chỉ được phép ở dev/staging kèm trace id và lý do.

## 8) KẾT LUẬN

Darkness Radar là tường thành uy tín.

Nếu Radar yếu đi → hệ chết vì sai âm thầm.

Nếu Radar mạnh đúng chỗ → Phase 1 sống lâu, 4V10 được bảo vệ.

# END OF MANIFEST

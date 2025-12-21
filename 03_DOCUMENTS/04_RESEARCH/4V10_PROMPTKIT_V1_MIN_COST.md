# 4V10_PROMPTKIT_V1_MIN_COST
Mục tiêu: giảm chi phí gọi 4V10 bằng 3 đòn
1) Giảm pixel: chỉ gửi ROI (block bài / dòng), không gửi full page
2) Giảm output tokens: bắt 4V10 trả JSON ngắn, không giải thích dài
3) Giảm số lần gọi: 1 phát ăn luôn (Phase01 phải chọn ROI tốt trước)

---

## A. OUTPUT CONTRACT (JSON ONLY)
4V10 bắt buộc trả JSON (không markdown, không giải thích dài).

### Schema v1 (ngắn nhất có thể)
{
  "ok": true/false,
  "reason_code": "OK" | "...",
  "confidence": 0.0-1.0,
  "equations": [
    {"raw":"...", "norm":"...", "type":"eq|expr|text", "line_id": 1}
  ],
  "answers": [
    {"qid":"1", "value":"...", "status":"OK|WRONG|UNCERTAIN"}
  ],
  "notes_short": "tối đa 120 ký tự"
}

Ràng buộc:
- equations tối đa 12 dòng (nếu nhiều hơn -> reason_code=TOO_MANY_LINES_NEED_SEGMENT)
- notes_short <= 120 ký tự
- Không thêm trường khác

---

## B. PROMPT 1 — READ_ROI_MIN (đọc ROI)
Dùng khi Phase01 xác định ROI rõ (block bài / cụm 1-5 câu) nhưng OCR local không đáng tin.

### SYSTEM
Bạn là máy đọc và chuẩn hóa bài toán toán học từ ẢNH ROI.
Chỉ trả về JSON theo schema v1. Không giải thích dài. Không markdown.

### USER (template)
Nhiệm vụ: đọc ROI ảnh (đã crop) và trích ra các biểu thức/toán.
Quy tắc:
- Ưu tiên biểu thức có dấu "=" hoặc phép toán rõ ràng.
- Chuẩn hóa dấu trừ: dùng "-" chuẩn, và nếu có số âm thì ghi dạng "(-3)".
- Nếu không chắc, vẫn trả nhưng status="UNCERTAIN".
- Nếu ROI quá nhỏ/nhòe -> ok=false, reason_code="REJECT_ROI_TOO_SMALL_OR_BLUR".

INPUT_META:
- paper_type: {PLAIN|LINED|LIGHT_GRID|OLY_DENSE}
- roi_id: "<TRACE_ID>"
- hint: "<ngắn: ví dụ 'cụm bài 1-5', hoặc 'dòng 6-10'>"

OUTPUT: JSON ONLY (schema v1)

---

## C. PROMPT 2 — OCR_FIX_MIN (sửa OCR rác)
Dùng khi Phase01/Tesseract đã có text thô, cần 4V10 chỉnh lại cho đúng (rẻ hơn tự đọc từ đầu nếu ROI ổn).

### SYSTEM
Bạn là bộ sửa lỗi OCR cho bài toán toán học.
Chỉ trả JSON theo schema v1. Không giải thích dài. Không markdown.

### USER (template)
Nhiệm vụ: nhận "OCR_TEXT" và sửa thành các biểu thức toán hợp lệ.
Quy tắc:
- Không bịa thêm bài mới. Chỉ sửa dựa trên OCR_TEXT.
- Nếu OCR_TEXT quá rác -> ok=false, reason_code="OCR_GARBLED_NEED_VISION".
- Chuẩn hóa dấu trừ và ngoặc như prompt READ_ROI_MIN.

INPUT_META:
- paper_type: {PLAIN|LINED|LIGHT_GRID|OLY_DENSE}
- roi_id: "<TRACE_ID>"
- ocr_conf: <0.0-1.0>

OCR_TEXT:
<<<
...dán text OCR ở đây...
>>>

OUTPUT: JSON ONLY (schema v1)

---

## D. COST RULES (bắt buộc)
1) Không gửi full page cho 4V10 trừ khi "FINAL_FALLBACK"
2) ROI mục tiêu:
   - block/cụm bài: rộng >= 600px, cao >= 250px (tùy ảnh)
   - hoặc 1-3 dòng rõ: cao >= 120px
3) Chỉ 1 lần gọi/ROI. Không retry nếu chưa đổi ROI.
4) Output tối đa:
   - equations <= 12
   - notes_short <= 120 ký tự

---

## E. REASON_CODE tối thiểu dùng thống nhất
- OK
- REJECT_ROI_TOO_SMALL_OR_BLUR
- REJECT_IMAGE_TOO_BLUR_OR_DARK
- OCR_GARBLED_NEED_VISION
- TOO_MANY_LINES_NEED_SEGMENT
- UNCERTAIN_OCR_LOW_CONF
- UNCERTAIN_SIGN_AMBIGUOUS
- UNCERTAIN_GRID_DENSE
- UNCERTAIN_LAYOUT_2COL_OR_COMPLEX

---

## F. ROUTING RULE (ngắn, rõ, tiết kiệm)
Input metrics từ Phase01:
- grid_ratio (0-1)
- blur_score (variance of Laplacian)
- ink_ratio (0-1)
- ocr_conf (0-1)

Rule V1:
1) Nếu blur_score < THRESH_BLUR_MIN -> REJECT_IMAGE_TOO_BLUR_OR_DARK (xin chụp lại)
2) Nếu grid_ratio >= THRESH_OLY_DENSE:
   - chọn ROI block (crop cụm bài) -> gọi 4V10 READ_ROI_MIN
3) Nếu grid_ratio < THRESH_OLY_DENSE:
   - chạy OCR local (tesseract_math_v5)
   - nếu ocr_conf >= THRESH_OCR_OK và symbols_ok=true -> Phase01 xử lý
   - else -> gọi 4V10 OCR_FIX_MIN (nếu OCR_TEXT còn “có nghĩa”), nếu rác -> READ_ROI_MIN

Gợi ý ngưỡng khởi tạo:
- THRESH_OLY_DENSE = 0.09~0.10  (thầy đang thấy IMG_014/015/016 ~0.10)
- THRESH_BLUR_MIN = 60~120 (tùy camera)
- THRESH_OCR_OK = 0.25 (mục tiêu 25% trở lên mới “có hy vọng”)

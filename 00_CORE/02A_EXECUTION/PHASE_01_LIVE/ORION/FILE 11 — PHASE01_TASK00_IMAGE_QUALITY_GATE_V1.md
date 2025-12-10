# PHASE 01 — TASK00 IMAGE QUALITY GATE

Version: V1
Owner: Minh Trí V2
Mục tiêu:

Lọc ảnh rác ngay từ đầu để giảm 20–40% chi phí hệ thống

Ngăn ảnh tệ lọt vào pipeline gây lỗi dây chuyền

Giáo dục người dùng chụp ảnh đúng (UX cải thiện theo thời gian)

Giữ pipeline ổn định cho Task01–Task06

## 0. Triết lý nền của Task00

Task00 không phải OCR.
Task00 không phải detect đề–lời giải.
Task00 chỉ làm 1 nhiệm vụ duy nhất:

👉 ĐÁNH GIÁ ẢNH ĐẦU VÀO & QUYẾT ĐỊNH CHO QUA HAY KHÔNG.

Task00 là cửa gác chi phí.
Một ảnh xấu mà lọt qua → các task sau tốn compute vô ích.

## 1. Output chuẩn của Task00
```json
{
  "image_id": "IMG_0001",
  "trace_id": "uuid_1234",
  "valid": true,
  "quality_score": 0.82,
  "orientation": 3.5,
  "quality_level": "warn",
  "message": "Ảnh hơi mờ, kết quả có thể không tối ưu. Vui lòng chụp rõ hơn.",
  "next_task": "Task01",
  "error_code": null
}
```
Lưu ý:

quality_score là số thực 0–1 (blur + brightness + contrast + noise).

quality_level là quyết định cuối cùng.

Nếu reject → next_task = null.

Nếu warn → vẫn cho đi tiếp nhưng gắn message.

Nếu accept → đi tiếp bình thường.

## 2. Mô hình 3 tầng quyết định chất lượng ảnh

Đây là phần “tử huyệt” – quyết định chi phí toàn hệ thống.

### 🔴 2.1. LEVEL 1 — REJECT (DỪNG NGAY)

Reject khi chắc chắn ảnh không thể xử lý được.

Điều kiện reject (chỉ cần 1 lỗi):
Nhóm lỗi	Điều kiện
Mờ nặng	blur_score < 0.25
Tối / Lóa / Trắng xoá	brightness < 0.15 hoặc brightness > 0.95
Độ phân giải thấp	min(width, height) < 480px
Nghiêng quá mức	
Không phải môn Toán	text classifier 100% sai
Không OCR được chữ nào	ocr_token_count == 0
Ảnh hỏng / base64 lỗi	decode_error = true
Crop không thể detect vùng nội dung	content_area < 20% ảnh
Output khi reject:
```json
{
  "valid": false,
  "quality_level": "reject",
  "message": "Ảnh quá mờ hoặc thiếu sáng. Vui lòng chụp lại.",
  "next_task": null,
  "error_code": "E00-03"
}
```
### 🟠 2.2. LEVEL 2 — WARN (CẢNH BÁO NHƯNG VẪN CHẤP NHẬN)

Ảnh chưa hoàn hảo nhưng vẫn xử lý được.

Điều kiện warn:

blur_score từ 0.25 → 0.35

ánh sáng hơi vàng nhưng OCR vẫn nhận 70%

hơi nghiêng 10–25°

có chút nhiễu nhưng không ảnh hưởng segmentation

nét bút chì hơi nhạt

một phần mép vở lọt vào ảnh nhưng nội dung vẫn đầy đủ

Output mẫu khi warn:
```json
{
  "valid": true,
  "quality_level": "warn",
  "message": "Ảnh hơi mờ, kết quả có thể không tối ưu. Lần sau chụp rõ hơn.",
  "next_task": "Task01"
}
```

🎯 Tác dụng UX:

Người dùng không bị làm khó

Nhưng được “gợi ý mềm” để lần sau chụp tốt hơn

Chất lượng ảnh sẽ tăng dần theo thời gian → giảm chi phí lâu dài

### 🟢 2.3. LEVEL 3 — ACCEPT (CHO QUA)

Ảnh đạt chuẩn chất lượng cho pipeline.

Điều kiện accept:

blur_score ≥ 0.35

OCR nhận tốt

Ánh sáng đủ

Không rung tay

Không lệch nhiều

Nội dung rõ ràng

## 3. Thuật toán quyết định chất lượng (Pseudo-code)
if decode_error: return REJECT(E00-01)

compute blur_score, brightness, contrast, noise, angle
ocr_probe = quick_ocr(image)

if blur_score < 0.25 or brightness < 0.15 or angle > 40°:
    return REJECT(E00-03)

if ocr_probe.tokens == 0:
    return REJECT(E00-02)

if blur_score < 0.35 or angle > 25° or brightness < 0.25:
    return WARN + CONTINUE(Task01)

return ACCEPT + CONTINUE(Task01)

## 4. Lý do Task00 là “tối ưu chi phí” mạnh nhất
(1) 20–35% ảnh học sinh gửi có vấn đề

→ loại sớm = tiết kiệm 80% compute 6 task sau.

(2) Task00 rất rẻ

blur_score, brightness, OCR thử nhanh = 5–15ms.

(3) Càng warn nhiều → người dùng càng chụp tốt hơn

→ chi phí hệ thống giảm theo thời gian.

(4) Giảm lỗi dây chuyền

→ giảm công sửa lỗi dev → giảm chi phí vận hành.

## 5. Cách Task00 ảnh hưởng toàn hệ thống (khoa học)
Hành vi Task00	Hệ quả hệ thống
Reject thông minh	giảm 20–40% chi phí
Warn tinh tế	cải thiện UX + giảm chi phí dài hạn
Accept chính xác	tăng chất lượng segmentation + parsing
Reject quá tay	mất người dùng
Warn quá ít	ảnh xấu tràn vào hệ thống

=> Phải tinh chỉnh cực khéo.

## 6. Error Map liên quan Task00

Task00 sử dụng các mã lỗi:

Mã	Ý nghĩa
E00-01	Ảnh không hợp lệ
E00-02	Sai môn học
E00-03	Ảnh mờ
E00-04 (optional)	Độ phân giải quá thấp
E00-05 (optional)	Góc nghiêng quá lớn
## 7. Tích hợp với Orchestrator

Orchestrator chỉ tiếp tục:

if quality_level == "reject": stop pipeline
if quality_level == "warn": continue with mark
if quality_level == "accept": continue

## 8. Tích hợp với Test Kit

Test Kit cần bổ sung 6 case Task00:

mờ nặng (phải reject)

tối đen (reject)

nghiêng quá 40° (reject)

nét nhạt (warn)

ánh sáng vàng (warn)

đẹp (accept)

## 9. Tích hợp với Orion Spec

Trong MASTER_SPEC, Task00 cần thêm:

vai trò “cửa lọc chi phí”

3-tier quality gate

thông điệp UX

Em sẽ sửa nếu thầy yêu cầu.

## 10. Kết luận

Task00 không chỉ là chấm ảnh.
Task00 là bộ lọc chi phí, bộ lọc chất lượng, và cơ chế giáo dục người dùng.

Làm Task00 tốt =
→ pipeline khỏe
→ chi phí thấp
→ lỗi giảm
→ chất lượng tăng
→ người dùng hài lòng
→ Phase 02 nhận dữ liệu siêu sạch

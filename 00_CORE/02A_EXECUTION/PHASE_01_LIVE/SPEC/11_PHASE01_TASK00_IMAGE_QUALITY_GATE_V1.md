# 📄 PHASE01_TASK00_IMAGE_QUALITY_GATE_V1.md

Full Content — Version 2 (Architect + Implementation Blueprint)

Owner: Minh Trí V2 — Hybrid Gene System (GPT + Kaito + Trí Tâm + Grok)

# 0. Purpose

Task00 là cửa gác chất lượng ảnh của toàn bộ Phase 01.
Vai trò của nó:

Reject sớm ảnh chất lượng thấp → giảm 20–40% chi phí hệ thống.

Warn ảnh không tối ưu nhưng vẫn xử lý được → cải thiện hành vi người dùng.

Accept ảnh tốt để pipeline chạy mượt.

Chuẩn hóa output cho Orchestrator và Task01.

Task00 không làm OCR, không parsing, không segmentation — chỉ đánh giá ảnh.

# 1. Scope

Task00 thực hiện các nhiệm vụ:

Kiểm tra tính hợp lệ của ảnh (base64 decode, độ phân giải).

Đánh giá chất lượng thô (blur/brightness/contrast/noise).

Phát hiện góc nghiêng (tilt detection).

Chạy OCR thử nhanh để kiểm tra khả năng nhận dạng.

Phân loại ảnh thành reject / warn / accept.

Gửi output JSON chuẩn để Orchestrator quyết định pipeline.

Không thực hiện:

Không bóc tách đề/lời

Không nhận dạng nội dung

Không crop

Không suy luận

Không sửa ảnh

# 2. Triết lý thiết kế (Architectural Philosophy)
(1) Reject sớm để giảm chi phí mạnh nhất

Ảnh tệ mà lọt vào Task01–Task06 → lãng phí compute 6 lần.
Reject sớm giảm 20–40% chi phí inference.

(2) Warn để giáo dục người dùng mà không gây khó chịu

Warn giúp người dùng biết cách chụp tốt hơn, nhưng không ngăn họ gửi bài.

(3) Accept phải chính xác nhưng không quá khắt khe

Học sinh không phải nhiếp ảnh gia.
Chúng ta cần độ “tha thứ hợp lý”.

(4) Output JSON phải đồng nhất

Để tránh rắc rối ở Orchestrator và Task01.

# 3. Output JSON Specification
```json
{
  "image_id": "string",
  "trace_id": "string",
  "valid": true,
  "quality_score": 0.75,
  "orientation": 5.4,
  "quality_level": "warn",
  "message": "Ảnh hơi mờ nhưng vẫn xử lý được.",
  "next_task": "Task01",
  "error_code": null
}
```
Trường dữ liệu:
Trường	Kiểu	Ý nghĩa
image_id	string	ID duy nhất của ảnh
trace_id	string	ID cho pipeline
valid	boolean	Ảnh hợp lệ hay không
quality_score	number (0–1)	Chất lượng ảnh tổng hợp
orientation	number	Góc nghiêng tính theo độ (0 = thẳng)
quality_level	string	"reject", "warn", "accept"
message	string/null	Thông báo UX
next_task	string/null	"Task01" hoặc null
error_code	string/null	E00-xx
# 4. Ba mức phân loại chất lượng ảnh (Reject – Warn – Accept)
🔴 4.1. REJECT (dừng pipeline)

Ảnh bị reject khi không thể xử lý được hoặc xử lý sẽ tốn chi phí vô ích.

Điều kiện Reject:

blur_score < 0.25

brightness < 0.15 hoặc > 0.95

resolution < 480p

|orientation| > 40°

OCR thử không nhận được ký tự nào

noise quá nặng (salt & pepper > 0.30)

base64 decode lỗi

Output mẫu:
```json
{
  "valid": false,
  "quality_score": 0.14,
  "orientation": 42.1,
  "quality_level": "reject",
  "message": "Ảnh quá mờ hoặc nghiêng quá mức. Vui lòng chụp lại.",
  "next_task": null,
  "error_code": "E00-03"
}
```
🟠 4.2. WARN (chấp nhận nhưng cảnh báo)

Ảnh chưa tốt, nhưng vẫn đủ để Task01–06 xử lý được.

Điều kiện Warn:

blur_score 0.25 → 0.35

orientation 10° → 25°

brightness hơi tối nhưng > 0.25

OCR nhận được < 70% ký tự

có nhiễu nhẹ

mép vở lọt vào nhưng nội dung đủ

Output mẫu:
```json
{
  "valid": true,
  "quality_score": 0.33,
  "orientation": 14.0,
  "quality_level": "warn",
  "message": "Ảnh hơi mờ/thiếu sáng. Lần sau chụp rõ hơn để có kết quả tốt.",
  "next_task": "Task01",
  "error_code": null
}
```
🟢 4.3. ACCEPT (ảnh tốt)
Điều kiện Accept:

blur_score ≥ 0.35

orientation ≤ 10°

OCR nhận tốt

ánh sáng đều

noise thấp

nội dung rõ ràng

Output mẫu:
```json
{
  "valid": true,
  "quality_score": 0.88,
  "orientation": 4.1,
  "quality_level": "accept",
  "message": null,
  "next_task": "Task01",
  "error_code": null
}
```
# 5. Cách tính các chỉ số chất lượng (Implementation Layer)
5.1. Blur Score

Gợi ý 2 thuật toán:

Variance of Laplacian (OpenCV)

Tenengrad method (Sobel gradient)

Chuẩn hóa về 0–1 bằng:

score = min(1, laplacian_var / 500)

5.2. Brightness Score
brightness = mean(image) / 255

5.3. Noise Score (optional)

Dùng Gaussian noise estimation hoặc median absolute deviation.

5.4. Orientation Detection

Dùng Hough Transform hoặc cv2.minAreaRect.

orientation = abs(angle_in_degree)

5.5. OCR Probe

Chạy OCR nhanh (tiny model) trong 5–10ms để kiểm tra:

if detected_tokens == 0 → reject

# 6. Pseudo-code tổng hợp cho Task00
decode = try_decode_base64(image)
if decode.error:
    return reject(E00-01)

blur = compute_blur(image)
brightness = compute_brightness(image)
orientation = compute_orientation(image)
probe = quick_ocr(image)

if blur < 0.25 or brightness < 0.15 or orientation > 40:
    return reject(E00-03)

if probe.tokens == 0:
    return reject(E00-02)

if blur < 0.35 or orientation > 25:
    return warn + continue(Task01)

return accept + continue(Task01)

# 7. Integration với Orchestrator

Orchestrator phải xử lý Task00 như sau:

response = Task00()

if response.quality_level == "reject":
    stop pipeline
    final_output.error_code = response.error_code
    final_output.human_review_flag = false
    return final_output

if response.quality_level == "warn":
    log_warning
    go_to(Task01)

if response.quality_level == "accept":
    go_to(Task01)

# 8. Integration với Observability

Ghi log:

task00_reject_low_quality

task00_warn_suboptimal_image

task00_input_stats (sampling 30–50%)

# 9. Test Kit Requirements (để QA kiểm thử)

Task00 cần test 6 loại ảnh:

Case	Kết quả mong đợi
Mờ nặng	reject
Tối đen	reject
Nghiêng 45°	reject
Hơi mờ	warn
Ánh sáng vàng	warn
Ảnh tốt	accept
# 10. Tối ưu chi phí (Cost Optimization Impact)

Task00 tốt → giảm chi phí mạnh nhất:

Reject sớm → giảm 20–40% compute

Warn → cải thiện ảnh tương lai

Accept → giảm lỗi dây chuyền

Tối ưu tổng chi phí Phase01

# KẾT LUẬN — DÒNG CUỐI FILE

Task00 là tử huyệt chi phí và bộ lọc chất lượng đầu vào.
Thiết kế đúng → hệ thống rẻ, nhẹ, nhanh, ổn định và bền vững hàng năm.

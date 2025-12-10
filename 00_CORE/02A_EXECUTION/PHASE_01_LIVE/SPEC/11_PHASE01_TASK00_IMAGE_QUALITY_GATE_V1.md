# 📄 PHASE01\_TASK00\_IMAGE\_QUALITY\_GATE\_V1.md

# Full Content — Version 2 (Architect + Implementation Blueprint)

# Owner: Minh Trí V2 — Hybrid Gene System (GPT + Kaito + Trí Tâm + Grok)

# \# 0. Purpose

# 

# Task00 là cửa gác chất lượng ảnh của toàn bộ Phase 01.

# Vai trò của nó:

# 

# Reject sớm ảnh chất lượng thấp → giảm 20–40% chi phí hệ thống.

# 

# Warn ảnh không tối ưu nhưng vẫn xử lý được → cải thiện hành vi người dùng.

# 

# Accept ảnh tốt để pipeline chạy mượt.

# 

# Chuẩn hóa output cho Orchestrator và Task01.

# 

# Task00 không làm OCR, không parsing, không segmentation — chỉ đánh giá ảnh.

# 

# \# 1. Scope

# 

# Task00 thực hiện các nhiệm vụ:

# 

# Kiểm tra tính hợp lệ của ảnh (base64 decode, độ phân giải).

# 

# Đánh giá chất lượng thô (blur/brightness/contrast/noise).

# 

# Phát hiện góc nghiêng (tilt detection).

# 

# Chạy OCR thử nhanh để kiểm tra khả năng nhận dạng.

# 

# Phân loại ảnh thành reject / warn / accept.

# 

# Gửi output JSON chuẩn để Orchestrator quyết định pipeline.

# 

# Không thực hiện:

# 

# Không bóc tách đề/lời

# 

# Không nhận dạng nội dung

# 

# Không crop

# 

# Không suy luận

# 

# Không sửa ảnh

# 

# \# 2. Triết lý thiết kế (Architectural Philosophy)

# (1) Reject sớm để giảm chi phí mạnh nhất

# 

# Ảnh tệ mà lọt vào Task01–Task06 → lãng phí compute 6 lần.

# Reject sớm giảm 20–40% chi phí inference.

# 

# (2) Warn để giáo dục người dùng mà không gây khó chịu

# 

# Warn giúp người dùng biết cách chụp tốt hơn, nhưng không ngăn họ gửi bài.

# 

# (3) Accept phải chính xác nhưng không quá khắt khe

# 

# Học sinh không phải nhiếp ảnh gia.

# Chúng ta cần độ “tha thứ hợp lý”.

# 

# (4) Output JSON phải đồng nhất

# 

# Để tránh rắc rối ở Orchestrator và Task01.

# 

# \# 3. Output JSON Specification

# ```json

# {

# &nbsp; "image\_id": "string",

# &nbsp; "trace\_id": "string",

# &nbsp; "valid": true,

# &nbsp; "quality\_score": 0.75,

# &nbsp; "orientation": 5.4,

# &nbsp; "quality\_level": "warn",

# &nbsp; "message": "Ảnh hơi mờ nhưng vẫn xử lý được.",

# &nbsp; "next\_task": "Task01",

# &nbsp; "error\_code": null

# }

# ```

# Trường dữ liệu:

# Trường	Kiểu	Ý nghĩa

# image\_id	string	ID duy nhất của ảnh

# trace\_id	string	ID cho pipeline

# valid	boolean	Ảnh hợp lệ hay không

# quality\_score	number (0–1)	Chất lượng ảnh tổng hợp

# orientation	number	Góc nghiêng tính theo độ (0 = thẳng)

# quality\_level	string	"reject", "warn", "accept"

# message	string/null	Thông báo UX

# next\_task	string/null	"Task01" hoặc null

# error\_code	string/null	E00-xx

# \# 4. Ba mức phân loại chất lượng ảnh (Reject – Warn – Accept)

# 🔴 4.1. REJECT (dừng pipeline)

# 

# Ảnh bị reject khi không thể xử lý được hoặc xử lý sẽ tốn chi phí vô ích.

# 

# Điều kiện Reject:

# 

# blur\_score < 0.25

# 

# brightness < 0.15 hoặc > 0.95

# 

# resolution < 480p

# 

# |orientation| > 40°

# 

# OCR thử không nhận được ký tự nào

# 

# noise quá nặng (salt \& pepper > 0.30)

# 

# base64 decode lỗi

# 

# Output mẫu:

# ```json

# {

# &nbsp; "valid": false,

# &nbsp; "quality\_score": 0.14,

# &nbsp; "orientation": 42.1,

# &nbsp; "quality\_level": "reject",

# &nbsp; "message": "Ảnh quá mờ hoặc nghiêng quá mức. Vui lòng chụp lại.",

# &nbsp; "next\_task": null,

# &nbsp; "error\_code": "E00-03"

# }

# ```

# 🟠 4.2. WARN (chấp nhận nhưng cảnh báo)

# 

# Ảnh chưa tốt, nhưng vẫn đủ để Task01–06 xử lý được.

# 

# Điều kiện Warn:

# 

# blur\_score 0.25 → 0.35

# 

# orientation 10° → 25°

# 

# brightness hơi tối nhưng > 0.25

# 

# OCR nhận được < 70% ký tự

# 

# có nhiễu nhẹ

# 

# mép vở lọt vào nhưng nội dung đủ

# 

# Output mẫu:

# ```json

# {

# &nbsp; "valid": true,

# &nbsp; "quality\_score": 0.33,

# &nbsp; "orientation": 14.0,

# &nbsp; "quality\_level": "warn",

# &nbsp; "message": "Ảnh hơi mờ/thiếu sáng. Lần sau chụp rõ hơn để có kết quả tốt.",

# &nbsp; "next\_task": "Task01",

# &nbsp; "error\_code": null

# }

# ```

# 🟢 4.3. ACCEPT (ảnh tốt)

# Điều kiện Accept:

# 

# blur\_score ≥ 0.35

# 

# orientation ≤ 10°

# 

# OCR nhận tốt

# 

# ánh sáng đều

# 

# noise thấp

# 

# nội dung rõ ràng

# 

# Output mẫu:

# ```json

# {

# &nbsp; "valid": true,

# &nbsp; "quality\_score": 0.88,

# &nbsp; "orientation": 4.1,

# &nbsp; "quality\_level": "accept",

# &nbsp; "message": null,

# &nbsp; "next\_task": "Task01",

# &nbsp; "error\_code": null

# }

# ```

# \# 5. Cách tính các chỉ số chất lượng (Implementation Layer)

# 5.1. Blur Score

# 

# Gợi ý 2 thuật toán:

# 

# Variance of Laplacian (OpenCV)

# 

# Tenengrad method (Sobel gradient)

# 

# Chuẩn hóa về 0–1 bằng:

# 

# score = min(1, laplacian\_var / 500)

# 

# 5.2. Brightness Score

# brightness = mean(image) / 255

# 

# 5.3. Noise Score (optional)

# 

# Dùng Gaussian noise estimation hoặc median absolute deviation.

# 

# 5.4. Orientation Detection

# 

# Dùng Hough Transform hoặc cv2.minAreaRect.

# 

# orientation = abs(angle\_in\_degree)

# 

# 5.5. OCR Probe

# 

# Chạy OCR nhanh (tiny model) trong 5–10ms để kiểm tra:

# 

# if detected\_tokens == 0 → reject

# 

# \# 6. Pseudo-code tổng hợp cho Task00

# decode = try\_decode\_base64(image)

# if decode.error:

# &nbsp;   return reject(E00-01)

# 

# blur = compute\_blur(image)

# brightness = compute\_brightness(image)

# orientation = compute\_orientation(image)

# probe = quick\_ocr(image)

# 

# if blur < 0.25 or brightness < 0.15 or orientation > 40:

# &nbsp;   return reject(E00-03)

# 

# if probe.tokens == 0:

# &nbsp;   return reject(E00-02)

# 

# if blur < 0.35 or orientation > 25:

# &nbsp;   return warn + continue(Task01)

# 

# return accept + continue(Task01)

# 

# \# 7. Integration với Orchestrator

# 

# Orchestrator phải xử lý Task00 như sau:

# 

# response = Task00()

# 

# if response.quality\_level == "reject":

# &nbsp;   stop pipeline

# &nbsp;   final\_output.error\_code = response.error\_code

# &nbsp;   final\_output.human\_review\_flag = false

# &nbsp;   return final\_output

# 

# if response.quality\_level == "warn":

# &nbsp;   log\_warning

# &nbsp;   go\_to(Task01)

# 

# if response.quality\_level == "accept":

# &nbsp;   go\_to(Task01)

# 

# \# 8. Integration với Observability

# 

# Ghi log:

# 

# task00\_reject\_low\_quality

# 

# task00\_warn\_suboptimal\_image

# 

# task00\_input\_stats (sampling 30–50%)

# 

# \# 9. Test Kit Requirements (để QA kiểm thử)

# 

# Task00 cần test 6 loại ảnh:

# 

# Case	Kết quả mong đợi

# Mờ nặng	reject

# Tối đen	reject

# Nghiêng 45°	reject

# Hơi mờ	warn

# Ánh sáng vàng	warn

# Ảnh tốt	accept

# \# 10. Tối ưu chi phí (Cost Optimization Impact)

# 

# Task00 tốt → giảm chi phí mạnh nhất:

# 

# Reject sớm → giảm 20–40% compute

# 

# Warn → cải thiện ảnh tương lai

# 

# Accept → giảm lỗi dây chuyền

# 

# Tối ưu tổng chi phí Phase01

# 

# \# KẾT LUẬN — DÒNG CUỐI FILE

# 

# Task00 là tử huyệt chi phí và bộ lọc chất lượng đầu vào.

# Thiết kế đúng → hệ thống rẻ, nhẹ, nhanh, ổn định và bền vững hàng năm.


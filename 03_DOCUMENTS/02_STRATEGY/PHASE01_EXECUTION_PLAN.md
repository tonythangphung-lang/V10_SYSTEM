# PHASE01_EXECUTION_PLAN

## I. ĐỊNH NGHĨA LẠI PHASE 1 (V6.1)

Phase 1 không còn là “bình phong phụ”
→ mà là trụ cột thương mại 80–90% sản lượng, cạnh tranh trực diện thị trường VN & khu vực.

Vai trò cốt lõi:

Xử lý ảnh dễ → trung bình (80–90%)

Giá rẻ – ổn định – dễ scale

Là “lớp lọc + tạo dòng tiền”

Che giấu sự tồn tại thực của 4V10

## II. ƯU – NHƯỢC ĐIỂM V6.1 (TỔNG HỢP Ý KIẾN AI)
✅ Ưu điểm (đã đạt)

Chi phí thấp thực tế: ~45–55đ/ảnh

Pipeline rõ ràng, dễ kiểm soát lỗi

Không phụ thuộc LLM reasoning nặng

Có thể triển khai đại trà (B2B, trường học, trung tâm)

⚠️ Nhược điểm (cần cải thiện)

Xử lý kém ca dị thường / nhiễu / đa bước

Dễ bị đối thủ copy kỹ thuật

Logic cứng → giới hạn trần chất lượng

➡️ Kết luận tập thể AI:
V6.1 không nâng cấp để thông minh hơn, mà tối ưu để rẻ – bền – ổn định hơn.

## III. KIẾN TRÚC THI CÔNG PHASE 1

Pipeline chuẩn
INPUT IMAGE
 → Task00 (Quality Gate)
 → Pre-segmentation
 → Rule-based extraction
 → Lightweight heuristic check
 → Output + score

Nguyên tắc:

❌ Không LLM reasoning sâu

❌ Không giữ context dài

❌ Không học

✅ Chạy nhanh – rẻ – quyết định dứt khoát

IV. TEST & QUALITY GATE
Test bắt buộc

Accuracy ≥ 92% với ảnh chuẩn

False negative < 5%

Reject đúng ≥ 95% ảnh khó

Cách test

Test mù (blind test)

Dataset thật (ảnh học sinh VN)

So sánh Phase 1 vs đối thủ OCR thương mại

## V. LỘ TRÌNH TRIỂN KHAI (12 TUẦN)
Giai đoạn 1 – 4 tuần

Cố định pipeline

Tối ưu chi phí infra

Chuẩn hóa log & reject

Giai đoạn 2 – 4 tuần

Load test

Tối ưu tốc độ

Chuẩn hóa API

Giai đoạn 3 – 4 tuần

Triển khai thật

Đo cost/ảnh

Khóa spec V6.1

## VI. CHI PHÍ & NHÂN LỰC
Chi phí

Infra: thấp – cố định

Chi phí/ảnh: 45–55đ

Không tăng theo độ khó

Nhân lực

1 kỹ sư hệ thống

1 người test nghiệp vụ

0 AI reasoning nặng

## VII. MỤC TIÊU CUỐI

Phase 1 = máy in tiền ổn định
→ nuôi 4V10
→ che giấu lõi chiến lược

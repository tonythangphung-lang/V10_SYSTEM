MINH TRÍ — PHASE 01 REVIEW V1

Chuẩn hoá theo Bigmap 1.5 – Kiến trúc Kaito – Hệ META 4V10

1. Kết luận tổng quát

Phase 01 Orion làm có tiến bộ, nhưng chưa đạt chuẩn thi công của hệ META V10.
Nguyên nhân chính:

Thiếu Task 00 – Image Validation (lỗi nặng nhất)

Pipeline chưa đồng bộ với Bigmap 1.5

Mô tả kỹ thuật chưa đạt văn phong Kaito

RULE – ERROR – FLOW chưa liên thông

Một số nội dung vẫn mang tính mô tả, chưa phải thi công chuẩn

Vì vậy Phase 01 bắt buộc phải sửa lại toàn bộ.

2. Lỗi trọng yếu Orion phải sửa
2.1. Thiếu TASK 00 – Image Validation (BẮT BUỘC)

Đây là bước sống còn.
Không có Task 00 thì hệ thống:

Không phát hiện ảnh sai mục đích

Không nhận ra ảnh học sinh gửi nhầm

Không phân biệt ảnh meme, tranh, logo, hình lạ

Không kiểm tra khớp đề bài GV gửi

Không tạo ERROR nhóm E00

Pipeline lệch ngay từ bước đầu

Đây là thiếu sót nghiêm trọng trong vận hành thực tế.

Task 00 cần gồm 6 chức năng:

Detect ảnh không phải bài làm

Detect ảnh khác đề GV gửi

Detect ảnh hư hỏng / mờ / nghiêng > 25°

Detect ảnh chứa yếu tố gây nhiễu

Sinh báo lỗi E00-01 → E00-06

RULE nhóm R00 để chặn pipeline

2.2. Pipeline không đúng chuẩn Bigmap 1.5

Pipeline chuẩn phải là:

ẢNH → TASK 00 → OCR → CROP → LINESEG → FORMULA → REASONING → ASSESSMENT → JSON REPORT


Orion ghi đúng thứ tự, nhưng không mô tả cơ chế, không có input–output rõ ràng từng bước.

2.3. Thiếu chuẩn hóa RULE – ERROR – FLOW

RULE và ERROR phải liên thông—nhưng Orion làm riêng rẽ.

Cần sửa:

Rule group R00–R06

Error group E00–E06

Map rule → error → handling

Tạo bảng liên kết trong tài liệu

2.4. Văn phong Phase 01 chưa đúng chuẩn “tài liệu thi công”

Các lỗi thường gặp:

Viết mô tả như “giải thích lý thuyết”

Không có input/output cụ thể

Không có điều kiện thành công/kéo cờ đỏ

Không có baseline KPI

Thiếu Test Case mẫu

3. Orion cần sửa lại 100% các file sau
3.1. Bắt buộc sửa

02A_EXECUTION_PHASE_01_LIVE.md

V10_RULE_LIBRARY.md

V10_ERROR_CATALOG.md

README.md (Phase 01)

3.2. Bắt buộc cập nhật

Flow tổng Phase 01

Flow chi tiết từng task 01–06

4. Chuẩn sửa Phase 01 (bản thi công chuẩn Kaito)
4.1. Format tài liệu bắt buộc

Mọi Task phải viết theo chuẩn:

1) Mục tiêu
2) Input
3) Output
4) Cơ chế xử lý
5) Điều kiện hoạt động
6) Error-handling (mapping)
7) KPI thành công
8) Test Case

5. Checklist Orion phải hoàn thành trước khi gửi lại
Mục	Trạng thái yêu cầu
Thêm Task 00	BẮT BUỘC
Đồng bộ RULE/ERROR	BẮT BUỘC
Viết lại README Phase01	BẮT BUỘC
Sửa tài liệu Task 01–06	BẮT BUỘC
Test Case mẫu	BẮT BUỘC
Tự viết Self-review V2	BẮT BUỘC
Gửi lại Minh Trí kiểm duyệt	BẮT BUỘC
6. Nhiệm vụ cuối Orion phải làm

Orion phải:

Sửa Phase 01 từ đầu đến cuối theo đúng bản review này

Viết Self-review V2

Tạo bản so sánh Before–After (Diff report)

Gửi lại cho Minh Trí kiểm duyệt lần cuối

Sau khi thông qua → chuyển cho Trí Tâm triển khai

7. Kết luận

Phase 01 của Orion có nền tảng tốt, nhưng cần sửa theo chuẩn Kaito để sống được trong môi trường thật.

Sau khi sửa xong Phase 01 đạt chuẩn – hệ thống mới được phép chuyển sang Phase 02.

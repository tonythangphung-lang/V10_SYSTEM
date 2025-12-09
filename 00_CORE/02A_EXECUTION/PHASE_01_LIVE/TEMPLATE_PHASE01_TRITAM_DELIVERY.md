PHASE 01 — TASKLOADER DELIVERY PACKAGE
Version: 3.1
Owner: V10 System
Purpose: Đặc tả kỹ thuật 7 TaskLoader nền tảng cho Pipeline xử lý ảnh bài toán

1. HEADER
Mục tiêu	Triển khai pipeline xử lý ảnh bài toán từ học sinh
Phiên bản	3.1
Ngày cập nhật	2025-12-09
Trạng thái	Đã review chuẩn hóa
2. PURPOSE
Cung cấp đặc tả kỹ thuật chi tiết cho 7 TaskLoader trong Phase 01, đảm bảo tính nhất quán trong phát triển và tích hợp hệ thống.

3. SCOPE
Áp dụng cho toàn bộ pipeline xử lý ảnh bài toán từ học sinh, từ khi nhận ảnh đến khi đánh giá kết quả.

4. TASKLOADER_00 — V10_IMAGE_VALIDATION
4.1 Purpose
Xác thực tính hợp lệ của ảnh đầu vào trước khi xử lý, giảm thiểu lỗi lan truyền trong pipeline.

4.2 Scope
Xử lý tất cả ảnh học sinh upload, định dạng JPG/PNG, kích thước 640x480 đến 4000x3000.

4.3 Input
json
{
  "image_id": "hs_001_math_001",
  "image_base64": "[base64_string]",
  "expected_subject": "toan",
  "metadata": {
    "student_id": "HS001",
    "upload_time": "2025-12-09T10:30:00Z",
    "source": "mobile_app"
  }
}
4.4 Output
json
{
  "is_valid": true,
  "reasons": [
    "image_clear",
    "subject_correct",
    "has_solution"
  ],
  "flags": {
    "blur_score": 0.85,
    "rotation_angle": 0.5,
    "is_wrong_subject": false,
    "is_wrong_image_type": false,
    "has_solution": true,
    "contrast_score": 0.78
  },
  "suggested_action": "CONTINUE",
  "confidence": 0.92,
  "next_task": "TaskLoader_01"
}
4.5 Logic
Kiểm tra độ mờ: Tính phương sai Laplace, ngưỡng > 100

Kiểm tra xoay: Phát hiện góc nghiêng > 15 độ

Kiểm tra môn học: OCR nhanh tìm từ khóa toán học

Kiểm tra loại ảnh: Phân loại ảnh bài toán vs ảnh khác

Kiểm tra lời giải: Phát hiện vùng chứa lời giải

Kiểm tra độ tương phản: Đánh giá độ rõ của chữ

Kiểm tra kích thước: Đảm bảo ảnh trong phạm vi cho phép

Kiểm tra tỷ lệ khung hình: 0.5 < width/height < 2.0

Kiểm tra định dạng: JPG/PNG hợp lệ

Kiểm tra mật độ chữ: Đảm bảo ảnh có nội dung chữ

4.6 Workflow
Nhận input JSON

Giải mã base64 thành ảnh

Chạy song song 10 bước kiểm tra

Tổng hợp kết quả

Quyết định hành động: CONTINUE/REUPLOAD/FORWARD

Trả kết quả JSON

4.7 KPI
Hạng mục	Mục tiêu
Phát hiện ảnh mờ	≥ 90%
Phát hiện ảnh xoay	≥ 95%
Phát hiện sai môn	≥ 95%
False positive rate	≤ 5%
Thời gian xử lý	< 1.5s
Throughput	100 ảnh/phút
4.8 Responsible
Vai trò	Nhiệm vụ
AI Model	Phát triển model phát hiện mờ/xoay
OCR Engine	Scan nhanh từ khóa
System Logic	Tổng hợp và ra quyết định
Integration	Code tích hợp
4.9 Notes
Edge cases: ảnh chụp màn hình, ảnh có watermark, ảnh vở ô vuông, ảnh bị che một phần.

5. TASKLOADER_01 — V10_OCR
5.1 Purpose
Chuyển đổi ảnh bài toán thành văn bản có cấu trúc, hỗ trợ cả chữ in và chữ viết tay.

5.2 Scope
Ảnh bài toán cấp 2-3, chữ viết tay học sinh Việt Nam, công thức toán cơ bản.

5.3 Input
json
{
  "image_id": "hs_001_math_001",
  "image_base64": "[base64_string]",
  "validation_result": {
    "is_valid": true,
    "flags": {
      "rotation_angle": 0.5,
      "blur_score": 0.85
    }
  }
}
5.4 Output
json
{
  "text_raw": "Đề bài: Tính diện tích hình vuông cạnh 5cm.\nLời giải: S = a² = 5² = 25.",
  "text_clean": "Đề bài: Tính diện tích hình vuông cạnh 5cm. Lời giải: S = a² = 5² = 25.",
  "lines": [
    {
      "line_num": 1,
      "text": "Đề bài: Tính diện tích hình vuông cạnh 5cm.",
      "confidence": 0.95,
      "bbox": [10, 20, 500, 40]
    },
    {
      "line_num": 2,
      "text": "Lời giải: S = a² = 5² = 25.",
      "confidence": 0.88,
      "bbox": [10, 70, 500, 90]
    }
  ],
  "confidence_overall": 0.92,
  "regions": [
    {
      "type": "problem_statement",
      "bbox": [10, 20, 500, 60],
      "text": "Đề bài: Tính diện tích hình vuông cạnh 5cm."
    },
    {
      "type": "solution_steps",
      "bbox": [10, 70, 500, 110],
      "text": "Lời giải: S = a² = 5² = 25."
    }
  ]
}
5.5 Logic
Tiền xử lý ảnh dựa trên validation flags

Chạy song song 2 OCR engine

Kết hợp kết quả bằng weighted voting

Xử lý hậu kỳ: spell check, chuẩn hóa

Phân tách dòng và vùng

5.6 Workflow
Nhận ảnh đã validate

Tiền xử lý: deskew, denoise

OCR ensemble processing

Post-processing

Line segmentation

Xuất kết quả JSON

5.7 KPI
Hạng mục	Mục tiêu
Character accuracy	≥ 85%
Word accuracy	≥ 80%
Formula recognition	≥ 75%
Processing time	≤ 3s
Handwriting support	95% samples
5.8 Responsible
Vai trò	Nhiệm vụ
OCR Engine	Tích hợp và tối ưu
Handwriting Model	Huấn luyện model
Post-processing	Chuẩn hóa văn bản
Performance	Tối ưu tốc độ
5.9 Notes
Dataset: 50,000 ảnh chữ viết tay học sinh. Giới hạn: chữ nghiêng >30°, công thức phức tạp.

6. TASKLOADER_02 — V10_CROP
6.1 Purpose
Tách ảnh bài toán thành các vùng chức năng riêng biệt.

6.2 Scope
Ảnh chứa nhiều vùng: đề bài, lời giải, hình vẽ, ghi chú.

7. TASKLOADER_03 — V10_LINE_SEGMENTATION
7.1 Purpose
Phân tách vùng lời giải thành từng dòng độc lập.

7.2 Scope
Ảnh có nhiều dòng chữ, khoảng cách dòng rõ ràng.

8. TASKLOADER_04 — V10_FORMULA_ENGINE
8.1 Purpose
Trích xuất và chuẩn hóa công thức toán học.

8.2 Scope
Các dạng công thức toán cơ bản: phân số, mũ, căn, phương trình.

9. TASKLOADER_05 — V10_REASONING_ENGINE
9.1 Purpose
Phân tích logic từng bước giải, xác định đúng/sai.

9.2 Scope
Bài toán từ đơn giản đến đa bước, logic suy luận trực tiếp.

10. TASKLOADER_06 — V10_ASSESSMENT_ENGINE
10.1 Purpose
Đánh giá tổng quan và cung cấp feedback chi tiết.

10.2 Scope
Các dạng toán THCS: đại số, hình học, số học.

11. CHECKLIST BÀN GIAO
Mục	Trạng thái	Ghi chú
Đủ 7 TaskLoader	✔️	Đã đầy đủ
Task 00 & 01 đầy đủ 10 mục	✔️	Đã hoàn thành
Task 02–06 có 3 mục chuẩn	✔️	Header, Purpose, Scope
Format JSON đúng chuẩn	✔️	Đã validate
Không lẫn Markdown vào JSON	✔️	Tách biệt rõ ràng
Trình bày đúng style guide	✔️	Theo chuẩn V10
Đã tự review	✔️	Kiểm tra tính nhất quán
12. NOTES
File này đã được chuẩn hóa theo V10 System Style Guide, sẵn sàng cho:

Review kỹ thuật vòng 2

Chuyển đổi sang code Python

Tích hợp vào hệ thống chính

END OF DOCUMENT

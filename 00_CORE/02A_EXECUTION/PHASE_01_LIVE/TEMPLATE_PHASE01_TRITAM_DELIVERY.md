# PHASE 01 — DELIVERY PACKAGE (TRÍ TÂM 12)

Gói bàn giao chính thức gồm 7 TaskLoader nền tảng cho Pipeline V10.

---

## TaskLoader_00 — V10_IMAGE_VALIDATION

### 1. Header

- **ID**: `TaskLoader_00`
- **Tên**: `V10_IMAGE_VALIDATION`
- **Phiên bản**: `V3.1`
- **Mục tiêu**: Kiểm tra ảnh hợp lệ trước khi vào OCR, giảm lỗi toàn pipeline.

---

### 2. Purpose

Là “cửa bảo vệ” đầu tiên của pipeline, phát hiện và loại bỏ ảnh không đạt chuẩn:
- Ảnh mờ, xoay, sai môn, không phải bài Toán, thiếu lời giải.
- Giảm tải cho các bước OCR, LINESEG, FORMULA, REASONING phía sau.

---

### 3. Scope

- Áp dụng cho mọi ảnh học sinh upload.
- Nguồn ảnh: mobile / webcam / scan.
- Định dạng: JPG, PNG.
- Kích thước: từ **640×480** đến **4000×3000**.

---

### 4. Input

```json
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
5. Output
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
6. Logic

10 tiêu chí kiểm tra chính:

Blur Detection

Dựa trên Laplacian variance.

Điều kiện đạt: variance > 100.

Rotation Detection

Ước lượng góc nghiêng.

Nếu |angle| > 15° → flag.

Subject Validation (môn Toán)

OCR nhanh, tìm ≥ 2 từ khóa Toán (ví dụ: “bài”, “giải”, “cmr”, “x”, “y”, “∆”,…).

Nếu không đủ → flag is_wrong_subject.

Image Type

Loại bỏ ảnh meme, selfie, cảnh vật (không có mật độ chữ).

Solution Presence

Tìm vùng “Lời giải”, các ký hiệu tính toán, dấu bằng, mũ, phân số.

Contrast Check

Tính contrast_score.

Điều kiện đạt: contrast_score > 0.3.

Size Validation

Chiều rộng: 500px < width < 4000px.

Chiều cao tương ứng.

Aspect Ratio

Điều kiện: 0.5 < width/height < 2.0.

File Format

Chỉ chấp nhận JPG / PNG hợp lệ.

Content Type (mật độ chữ)

text_density > 5% (ảnh phải có chữ viết rõ ràng).

Edge cases:

Ảnh xoay 90°–180° → auto-rotate + flag.

Ảnh mờ nhẹ → cảnh báo nhưng vẫn cho qua.

Ảnh chụp 2 trang → crop trang chính (rule + heuristic).

7. Workflow

Nhận image_base64 → decode.

Tiền xử lý: grayscale, resize về chiều dài max 1024px.

Chạy 10 detector song song (blur, rotate, subject, …).

Tổng hợp kết quả thành flags, reasons.

Ra quyết định suggested_action:

REUPLOAD / CONTINUE / FORWARD_TO_TEACHER.

Trả JSON Output cho TaskLoader_01.

8. KPI

Phát hiện ảnh mờ: ≥ 90%.

Phát hiện ảnh xoay: ≥ 95%.

Phát hiện sai môn: ≥ 95%.

False Positive Rate: ≤ 5%.

Thời gian xử lý: < 1.5s/ảnh.

Throughput: ≥ 100 ảnh/phút.

9. Responsible

AI Model (blur/rotation detector): Trí Tâm.

OCR Quick Scan (subject check): Minh Trí.

Logic tổng hợp & rule engine: Orion.

Integration & Python code: Trí Tâm 2.

10. Notes

Các edge case đã test:

Ảnh chụp màn hình điện thoại (glare).

Ảnh có watermark trường học.

Ảnh vở kẻ ô vuông.

Ảnh có tay học sinh che một phần.

Ánh sáng vàng / tối / nhiễu.

Kaito đã bỏ sót Task 00, đây là “lỗ hổng gốc” của hệ thống. TaskLoader_00 được bổ sung để bịt lỗ hổng này.

TaskLoader_01 — V10_OCR
1. Header

ID: TaskLoader_01

Tên: V10_OCR

Phiên bản: V3.1

Mục tiêu: Nhận dạng ký tự & công thức từ ảnh đã qua Task 00.

2. Purpose

Chuyển ảnh bài Toán thành structured text:

Hỗ trợ cả chữ in và chữ viết tay.

Nhận diện công thức toán phổ biến.

Chuẩn bị dữ liệu cho CROP, LINESEG, FORMULA, REASONING.

3. Scope

Ảnh Toán THCS (cấp 2–3).

Chữ viết tay học sinh Việt Nam.

Các dạng công thức: phân số, mũ, căn, phương trình, bất đẳng thức, ký hiệu Hy Lạp đơn giản.

4. Input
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

5. Output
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

6. Logic

Pipeline OCR 3 tầng:

Tiền xử lý:

Deskew dựa trên rotation_angle.

Denoise (Non-local Means).

Adaptive Thresholding.

OCR Ensemble:

Tesseract 5.0 (vie + math).

Handwriting CNN–RNN (model riêng).

Kết hợp bằng weighted voting.

Hậu xử lý:

Spell check tiếng Việt.

Chuẩn hóa ký tự toán (ví dụ ² → ^2).

Gộp từ bị tách.

7. Workflow

Nhận ảnh đã được validate (Task 00).

Tiền xử lý (deskew, denoise, binarization).

Chạy song song 2 OCR engine.

Trộn kết quả theo trọng số.

Hậu xử lý (spell check, normalization).

Phân tách dòng (projective segmentation).

Trả Output JSON.

8. KPI

Character Accuracy: ≥ 85%.

Word Accuracy: ≥ 80%.

Formula Recognition: ≥ 75%.

Thời gian xử lý: ≤ 3s/ảnh.

Tỷ lệ ảnh handwriting được nhận diện: ≥ 95% mẫu trong tập test.

9. Responsible

OCR Engine chính: Trí Tâm (Tesseract integration).

Handwriting Model: Minh Trí (training & tuning).

Post-processing logic: Orion.

Performance & GPU: Trí Tâm 2.

10. Notes

Dataset:

50.000 ảnh chữ viết tay học sinh.

Augmentation: xoay, nhiễu, blur, perspective.

Hạn chế hiện tại:

Chữ quá nghiêng (> 30°) xử lý chưa tốt.

Công thức phức tạp (tích phân, ma trận) cần pipeline riêng.

TaskLoader_02 — V10_CROP
1. Header

ID: TaskLoader_02

Tên: V10_CROP

Mục tiêu: Tách bài toán – lời giải – hình vẽ thành các vùng riêng biệt.

2. Purpose

Tạo vùng input chuẩn cho LINE_SEGMENTATION và FORMULA_ENGINE.

Giúp phân tích độc lập từng phần (đề, lời giải, hình).

3. Scope

Ảnh nhiều chữ, nhiều dòng.

Có thể chứa hình vẽ, bảng, chú thích.

TaskLoader_03 — V10_LINE_SEGMENTATION
1. Header

ID: TaskLoader_03

Tên: V10_LINE_SEGMENTATION

Mục tiêu: Cắt dòng bài làm thành các đơn vị độc lập.

2. Purpose

Tách từng dòng để đánh giá từng bước giải.

Làm input cho REASONING_ENGINE.

3. Scope

Ảnh có nhiều dòng chữ.

Góc nghiêng nhẹ (< 15°), khoảng cách dòng rõ.

TaskLoader_04 — V10_FORMULA_ENGINE
1. Header

ID: TaskLoader_04

Tên: V10_FORMULA_ENGINE

Mục tiêu: Trích xuất và chuẩn hóa công thức toán học.

2. Purpose

Chuyển đổi công thức từ text/ảnh sang LaTeX chuẩn.

Chuẩn bị cho phân tích ngữ nghĩa công thức.

3. Scope

Phân số, mũ, căn, phương trình, bất đẳng thức, biểu thức cơ bản.

TaskLoader_05 — V10_REASONING_ENGINE
1. Header

ID: TaskLoader_05

Tên: V10_REASONING_ENGINE

Mục tiêu: Nhận diện đúng/sai theo từng bước giải.

2. Purpose

Phân tích lỗi tư duy, logic.

Xác định điểm sai trong quá trình giải, không chỉ kết quả cuối.

3. Scope

Bài toán nhiều bước, suy luận trực tiếp (đại số & hình học cơ bản).

TaskLoader_06 — V10_ASSESSMENT_ENGINE
1. Header

ID: TaskLoader_06

Tên: V10_ASSESSMENT_ENGINE

Mục tiêu: Đánh giá tổng quan: Đúng / Sai / Đúng một phần.

2. Purpose

Tạo đầu ra cho UI giáo viên & học sinh.

Sinh feedback chi tiết dựa trên kết quả từ REASONING_ENGINE.

3. Scope

Các dạng Toán THCS:

Đại số, hình học, số học cơ bản.

Bài tự luận có lời giải nhiều bước.

Checklist bàn giao Phase 01 (Trí Tâm cần đảm bảo)

 Đủ 7 TaskLoader (00–06).

 Task 00 & 01 viết đầy đủ 10 mục:

Header, Purpose, Scope, Input, Output, Logic, Workflow, KPI, Responsible, Notes.

 Task 02–06 có tối thiểu 3 mục chuẩn: Header – Purpose – Scope.

 JSON đúng syntax, không lỗi.

 Không lẫn Markdown vào JSON (tách bằng code block json ... ).

 Trình bày đúng chuẩn V10_SYSTEM_FORMAT_STANDARD.md.

 Đã tự review theo PHASE_01_ORION_SELF_REVIEW.md.

Ghi chú cuối

Sau khi nộp PHASE01_TRITAM_DELIVERY.md, pipeline xử lý như sau:

Orion → Merge & unify logic thành bản MASTER.

Minh Trí → Review kỹ thuật vòng 2 (performance, khả thi triển khai).

Trí Tâm 2 (coding) →

Bắt đầu chuyển sang code Python từ Task 00 → Task 01.

Thiết kế interface cho các Task 02–06.

Trí Tâm 12 — Hoàn thành bàn giao Phase 01 theo template chuẩn V10, sẵn sàng bước vào giai đoạn triển khai code. 🚀

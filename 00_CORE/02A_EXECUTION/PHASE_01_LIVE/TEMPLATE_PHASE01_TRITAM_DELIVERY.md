# PHASE 01 — DELIVERY PACKAGE (TRI TAM 12)

## TaskLoader_00 — V10_IMAGE_VALIDATION

### Header
- ID: TaskLoader_00
- Name: V10_IMAGE_VALIDATION
- Version: V3.1

### Purpose
Kiểm tra ảnh hợp lệ trước khi vào OCR: mờ, xoay, sai môn, không phải bài toán, thiếu lời giải.

### Scope
Ảnh từ mobile, camera, scan. JPG/PNG. Kích thước 640×480–4000×3000.

### Input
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
```
### Output
```json
{
  "is_valid": true,
  "reasons": ["image_clear", "subject_correct", "has_solution"],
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
```
### Logic
10 tiêu chí kiểm tra: blur, rotation, subject, image type, solution presence, contrast, size, aspect ratio, file format, text density.

### Workflow
1. Decode ảnh
2. Tiền xử lý
3. Chạy 10 detector song song
4. Tổng hợp flags
5. Xuất JSON

### KPI
- Blur detect ≥ 90%
- Rotation detect ≥ 95%
- Wrong subject detect ≥ 95%
- FPR ≤ 5%
- Time ≤ 1.5s

### Responsible
- Blur/Rotation: Tri Tam
- OCR quick scan: Minh Tri
- Rule Engine: Orion
- Integration: Tri Tam 2

### Notes
Task 00 bổ sung để bịt lỗ hổng Kaito bỏ sót.

---

## TaskLoader_01 — V10_OCR

### Header
ID: TaskLoader_01  
Name: V10_OCR

### Purpose
Nhận dạng ký tự & công thức toán.

### Scope
Chữ viết tay học sinh, đề Toán cấp 2–3.

### Input
```json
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
```
### Output
```json
{
  "text_raw": "Đề bài: Tính diện tích hình vuông cạnh 5cm.\nLời giải: S = a² = 5² = 25.",
  "text_clean": "Đề bài: Tính diện tích hình vuông cạnh 5cm. Lời giải: S = a² = 5² = 25.",
  "lines": [
    { "line_num": 1, "text": "Đề bài...", "confidence": 0.95,
      "bbox": [10,20,500,40] }
  ],
  "confidence_overall": 0.92
}
```
### Logic
OCR 3 tầng: preprocessing, OCR ensemble, postprocessing.

---

## TaskLoader_02 — V10_CROP
### Header
ID: TaskLoader_02  
Purpose: Tách đề – lời giải – hình vẽ.  
Scope: Ảnh nhiều chữ, nhiều vùng.

---

## TaskLoader_03 — V10_LINE_SEGMENTATION
### Header
ID: TaskLoader_03  
Purpose: Cắt dòng.  
Scope: Bài nhiều dòng, viết tay.

---

## TaskLoader_04 — V10_FORMULA_ENGINE
### Header
ID: TaskLoader_04  
Purpose: Chuẩn hóa công thức sang LaTeX.  
Scope: Phân số, mũ, căn, phương trình.

---

## TaskLoader_05 — V10_REASONING_ENGINE
### Header
ID: TaskLoader_05  
Purpose: Phân tích logic từng bước.  
Scope: Đại số + hình học cơ bản.

---

## TaskLoader_06 — V10_ASSESSMENT_ENGINE
### Header
ID: TaskLoader_06  
Purpose: Đánh giá đúng/sai; tạo feedback.  
Scope: Tự luận nhiều bước.

---

## Checklist Delivery Phase 01
- Đủ 7 file TaskLoader (00–06)
- Task 00–01 đầy đủ 10 mục
- Task 02–06 có header–purpose–scope
- JSON tách code block đúng chuẩn
- Không lẫn ký tự ẩn
- Đúng format V10


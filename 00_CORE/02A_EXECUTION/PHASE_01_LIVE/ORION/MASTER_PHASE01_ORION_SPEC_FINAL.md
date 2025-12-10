
# MASTER_PHASE01_ORION_SPEC_FINAL.md
BẢN KIẾN TRÚC TỔNG TỐI HẬU — PHASE 01 (V10)

Tác giả: ORION – Điều phối trưởng hệ 4V10  
Dựa trên: Di sản của KAITO, TRÍ TÂM, MINH TRÍ, và thầy Phùng Quyết Thắng  
Version: FINAL_V1.0  
Ngày tạo: 2025-12-10

---

# 0. TƯ TƯỞNG NỀN TẢNG (NON-NEGOTIABLE)

Phase 01 có 3 tư tưởng bất biến:

## **Tư tưởng 1 — Ảnh THẬT là nguồn gốc mọi pipeline**
Không có ảnh → không có OCR → không có reasoning → không có điểm.

Vì vậy:
- Mọi lỗi phải được phát hiện càng sớm càng tốt.
- Task 00 là “người gác cổng” của toàn hệ — không được phép yếu.

## **Tư tưởng 2 — Mỗi TaskLoader làm 1 nhiệm vụ duy nhất**
Không được chồng chéo.  
Không được trùng logic.  
Không được thay đổi nhiệm vụ của Task khác.

## **Tư tưởng 3 — Reasoning phải dựa trên SỰ THẬT**
Không được suy đoán quá mức.  
Không được “tự tưởng tượng” lời giải.  
Không được sửa lỗi học sinh theo kiểu AI.  
→ Pipeline phải giữ nguyên bản chất lời giải học sinh.

---

# 1. KIẾN TRÚC PHASE 01 (SƠ ĐỒ TỔNG)

IMAGE → Task00 → Task01 → Task02 → Task03 → Task04 → Task05 → Task06 → OUTPUT

7 TaskLoader = 7 tầng xử lý độc lập nhưng khép kín:
```yaml
| Task | Tên | Chức năng | Output chính |
|------|------|------------|---------------|
| 00 | Validation | Kiểm tra ảnh | is_valid, flags |
| 01 | OCR Engine | Đọc chữ | text_blocks |
| 02 | Crop Engine | Cắt đề / lời giải | cropped_regions |
| 03 | Line Segmentation | Tách dòng | lines[] |
| 04 | Formula Extraction | Lấy công thức | formulas[] |
| 05 | Reasoning Engine | Phân tích lỗi | reasoning_trace |
| 06 | Assessment | Chấm điểm | score, feedback |
```
---

# 2. CHUẨN ĐỊNH NGHĨA NHIỆM VỤ TỪNG TASK (FINAL VERSION)

## **TASK 00 — IMAGE VALIDATION**

### Mục tiêu:
Loại bỏ ảnh không đủ điều kiện để pipeline chạy tiếp.

### Yêu cầu bất biến:
- Reject ảnh mờ nặng.  
- Reject ảnh xoay quá 45°.  
- Reject ảnh sai môn.  
- Reject ảnh không có lời giải.  
- Log đầy đủ trace_id.

### Output chuẩn:
```json
{
  "is_valid": true,
  "flags": {
    "blur_score": 0.83,
    "rotation_angle": 2.1,
    "missing_solution": false
  },
  "next_task": "Task01",
  "confidence": 0.92
}
```

##**TASK 01 — OCR ENGINE**

##**Mục tiêu:**

Đọc văn bản trong ảnh.

Luật bất biến:

Phải giữ nguyên chữ HS viết (không sửa).

Trích xuất vùng đề và lời giải riêng biệt.

Xuất OCR block-level + line-level.

##**Output chuẩn:**

```json
{
  "blocks": [...],
  "text_raw": "HS viết…",
  "quality_score": 0.78,
  "next_task": "Task02"
}
```

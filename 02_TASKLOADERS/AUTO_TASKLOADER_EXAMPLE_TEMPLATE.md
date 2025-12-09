
---

# ✅ **AUTO_TASKLOADER_EXAMPLE_TEMPLATE.md**  
*(Mẫu chuẩn mà mọi TaskLoader phải theo — cực sạch — cực chuyên nghiệp)*

```md
# TaskLoader_XX_V10_NAME

---

## 1. Header
- **ID:** TaskLoader_XX  
- **Version:** v1.0  
- **Category:** Module / Engine / Utility  
- **Phase:** 01–05  

---

## 2. Purpose
Mô tả mục tiêu ngắn gọn, dễ hiểu, đúng bản chất nghiệp vụ.

---

## 3. Scope
- Phần nào thuộc phạm vi xử lý  
- Phần nào không thuộc phạm vi  

---

## 4. Input
Ví dụ chuẩn:

```json
{
  "image_id": "123456",
  "image_bytes": "...",
  "metadata": {
    "student_id": "A001",
    "grade": "6"
  }
}
```
5. Output
   
```json
Ví dụ chuẩn:

{
  "valid": true,
  "reasons": [],
  "flags": {
    "too_blurry": false,
    "maybe_wrong_subject": false
  }
}
```
6. Logic

B1: Nhận ảnh thô

B2: Áp dụng Rule 01

B3: Phân tích kết quả

B4: Xác định output

7. Workflow

Nhận input

Kiểm tra định dạng

Chạy module

Tổng hợp kết quả

Xuất output

8. KPI

Accuracy ≥ 85%

Runtime ≤ 0.8s / ảnh

9. Responsible

Orion – Thiết kế

Minh Trí – QA

Trí Tâm – Code implementation

10. Notes

Ghi chú đặc biệt (nếu có)

Không chứa JSON

Không chứa bảng

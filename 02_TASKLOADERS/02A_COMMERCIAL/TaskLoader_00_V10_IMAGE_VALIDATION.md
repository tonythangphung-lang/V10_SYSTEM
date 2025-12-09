# TaskLoader_00_V10_IMAGE_VALIDATION.md  
### V10 – IMAGE / INPUT INTENT VALIDATION  
### “Gác cổng cho toàn bộ hệ thống 4V10”

---

## 0. BỐI CẢNH

Trong thực tế dạy học (Azota, Zalo, LMS…), học sinh:

- gửi nhầm ảnh đề, nhầm môn, nhầm buổi kiểm tra  
- gửi ảnh không phải bài làm (avatar, hình con chim bồ câu, meme…)  
- gửi ảnh mờ, rung tay, xoay ngang, bị che, thiếu nửa trang  

Nếu V10 **không có lớp gác cổng**, mọi pipeline phía sau (OCR, LineSeg, Reasoning, Assessment) đều trở nên vô nghĩa và gây mất niềm tin giáo viên.

**Task 00** vì thế được bổ sung như “cửa kiểm soát đầu tiên” trước Task 01–06.

---

## 1. MỤC TIÊU

1. Phát hiện **ảnh không hợp lệ** trước khi vào OCR:
   - Không phải ảnh bài làm Toán.
   - Ảnh sai đề / sai ca kiểm tra.
   - Ảnh mờ / bị xoay / che khuất quá nhiều.
2. Gắn **mã lỗi nhóm E00** tương ứng với từng tình huống.
3. Kích hoạt **nhóm RULE R00**:
   - Quyết định: chặn hoàn toàn / cảnh báo / cho qua có điều kiện.
4. Trả về **thông điệp sư phạm mềm** cho học sinh & giáo viên:
   - Ví dụ: “Con gửi nhầm ảnh cho thầy rồi, con chụp lại bài kiểm tra giúp thầy nhé.”

---

## 2. PHẠM VI

- Áp dụng cho **mọi ảnh** đi vào hệ V10:
  - Ảnh Azota, Zalo, LMS, upload web, v.v.
- **Chỉ kiểm tra tính hợp lệ input**, không chấm điểm.
- Sau Task 00, nếu `valid = false`:
  - **Dừng** pipeline 01–06.
- Sau Task 00, nếu `valid = true`:
  - Ảnh được chuyển sang Task 01 – OCR ENGINE.

---

## 3. INPUT

```json
{
  "image_id": "string",
  "image_bytes": "...",
  "metadata": {
    "student_id": "optional",
    "exam_id": "optional",
    "subject": "MATH",
    "grade": "6",
    "timestamp": "...",
    "expected_template_id": "optional"
  }
}

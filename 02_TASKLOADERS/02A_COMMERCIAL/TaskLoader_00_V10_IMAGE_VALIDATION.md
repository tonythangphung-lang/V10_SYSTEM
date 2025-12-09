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


**## 4. OUTPUT**
{
  "image_id": "string",
  "valid": true/false,
  "reasons": ["E00-01", "E00-03"],
  "flags": {
    "maybe_not_math": true/false,
    "maybe_wrong_exam": true/false,
    "too_blurry": true/false,
    "too_rotated": true/false,
    "too_much_noise": true/false
  },
  "suggested_action": "REUPLOAD | FORWARD_TO_TEACHER | CONTINUE_WITH_WARNING",
  "human_message_student": "Con gửi nhầm ảnh cho thầy rồi, con chụp lại bài kiểm tra giúp thầy nhé.",
  "human_message_teacher": "Ảnh này không phải bài làm Toán / sai đề / chất lượng quá thấp, hệ thống đề nghị yêu cầu HS chụp lại."
}

------
markdown
**## 5. CƠ CHẾ XỬ LÝ (LOGIC)**
5.1. Phát hiện “không phải bài làm Toán” (E00-01)

Dùng model phân loại ảnh coarse:

class: math_paper, text_generic, photo_object, photo_person, illustration, other.

Nếu xác suất math_paper < threshold →
E00-01: IMAGE_NOT_A_MATH_PAPER, valid = false.

Ví dụ:

Ảnh con chim bồ câu, tranh vẽ, logo, ảnh gia đình → E00-01.

5.2. Phát hiện “sai đề / sai buổi kiểm tra” (E00-02)

Nếu metadata.expected_template_id có mặt:

Trích “fingerprint” layout của ảnh:

số dòng lớn, vùng tiêu đề, khung đề, mã đề, logo…

So sánh với template của buổi kiểm tra:

nếu khác quá ngưỡng → maybe_wrong_exam = true.

Sinh lỗi:

E00-02: MISMATCH_EXAM_TEMPLATE.

Ví dụ:

Buổi 18 đề nền xanh 6 bài → HS gửi ảnh buổi 16 (đề khác).

5.3. Phát hiện “ảnh mờ / thiếu nét nghiêm trọng” (E00-03)

Tính độ sắc nét (variance of Laplacian, v.v.).

Nếu < threshold:

E00-03: IMAGE_TOO_BLURRY, valid = false.

5.4. Phát hiện “ảnh xoay / lật quá mức” (E00-04)

Dò hướng thớ giấy / đường kẻ ô ly.

Nếu góc xoay > 25–30°:

cố gắng auto rotate.

Nếu vẫn không thẳng:

E00-04: IMAGE_ROTATION_TOO_LARGE, valid = false

gợi ý HS chụp lại.

5.5. Phát hiện “nhiễu / che khuất nặng” (E00-05)

Phân tích:

vùng sticker, vẽ chèn, watermark, giấy đè lên, bóng tay…

Nếu tỉ lệ nhiễu > ngưỡng X% diện tích:

E00-05: IMAGE_TOO_NOISY_OR_OCCLUDED, valid = false.

5.6. Định dạng / kích thước không hỗ trợ (E00-06)

File hỏng, kích thước quá nhỏ, định dạng không đọc được:

E00-06: IMAGE_FORMAT_OR_SIZE_INVALID, valid = false.

6. NHÓM ERROR E00 & RULE R00
6.1. Bảng mã lỗi (E00-xx)
| Mã lỗi | Mô tả ngắn                                     | Hành động mặc định           |
| ------ | ---------------------------------------------- | ---------------------------- |
| E00-01 | Không phải ảnh bài làm Toán                    | Chặn, yêu cầu HS gửi lại     |
| E00-02 | Sai đề / sai buổi kiểm tra                     | Chặn, yêu cầu HS gửi đúng đề |
| E00-03 | Ảnh quá mờ                                     | Chặn, yêu cầu chụp lại       |
| E00-04 | Ảnh xoay/lật quá lớn, auto-rotate vẫn thất bại | Chặn, yêu cầu chụp lại       |
| E00-05 | Nhiễu / che khuất quá nhiều                    | Chặn, yêu cầu chụp lại       |
| E00-06 | Định dạng / kích thước ảnh không hợp lệ        | Chặn, yêu cầu upload lại     |

6.2. RULE R00-xx

R00-01 – DENY_NON_MATH_IMAGE

Nếu maybe_not_math = true → valid = false, E00-01.

R00-02 – DENY_WRONG_EXAM

Nếu maybe_wrong_exam = true → valid = false, E00-02.

R00-03 – DENY_LOW_QUALITY

Nếu quá mờ / quá nhiễu / kích thước quá nhỏ → valid = false, E00-03/05/06.

R00-04 – SAFE_FAIL_ROTATION

Nếu auto-rotate thất bại → valid = false, E00-04.

7. KPI

Recall phát hiện ảnh không phải bài làm (E00-01)

≥ 98% trên bộ test 200 ảnh (logo, tranh, avatar…).

Sai đề / sai buổi kiểm tra (E00-02)

≥ 95% case được phát hiện.

Sai chặn nhầm (false positive) trên ảnh hợp lệ

≤ 2%.

Thời gian kiểm tra Task 00:

≤ 300ms/ảnh (mục tiêu) trên server tiêu chuẩn.

8. TEST CASE TỐI THIỂU

Bộ 50 ảnh “rác”:

tranh, avatar, logo, chim bồ câu, phong cảnh…

Bộ 30 ảnh “sai đề”:

đề buổi khác, môn khác, lớp khác.

Bộ 30 ảnh mờ / rung / xoay nghiêng.

Bộ 40 ảnh bài làm chuẩn:

phải pass Task 00 (valid = true).

Kết quả & log sẽ lưu vào PHASE_01_TEST_SUITE_50_IMAGES.md và log hệ thống.

9. PHÂN CÔNG

Thiết kế logic: Kaito (di sản) + Orion (bổ sung Task 00)

Review & phản biện: Minh Trí

Thực chiến & kiểm thử: Trí Tâm

Quyết định cuối & điều chỉnh theo thực tế lớp học: thầy Thắng.

10. GHI CHÚ

Task 00 là bước bắt buộc trong Phase 01.

Mọi pipeline sau (Task 01–06) chỉ chạy nếu valid = true.

Nếu valid = false, nhiệm vụ quan trọng nhất:

Thông báo rõ ràng, tôn trọng học sinh, giúp các em sửa sai, giữ tinh thần Tâm – Minh – Chính – Tuệ của 4V10.


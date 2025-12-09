AUTO_TASKLOADER_RULES.md

Quy tắc tự động áp dụng cho toàn bộ hệ TaskLoader V10

1. Purpose

Bộ quy tắc này định nghĩa cách viết – cách đọc – cách triển khai – cách kiểm thử cho mọi TaskLoader trong hệ sinh thái V10.
Mục tiêu:

Không sai format khi lên GitHub

Không lệch triết lý Kaito

Giúp Trí Tâm convert → code nhanh, không hiểu sai

Giúp Minh Trí kiểm thử chuẩn

Giúp 4V10 mở rộng lên 100V10 mà không vỡ hệ thống

2. Scope

Áp dụng cho tất cả file:

TaskLoader_XX_*.md

Tất cả Phase Execution

Master Overview

Các tài liệu kỹ thuật liên quan tới engine V10

3. Format Rules (BẮT BUỘC)
3.1 Cấu trúc một file TaskLoader

Tất cả phải theo thứ tự sau:

Header

Purpose

Scope

Input

Output

Logic

Workflow

KPI

Responsible

Notes

4. Quy tắc viết JSON
4.1 Ví dụ JSON đúng chuẩn
{
  "key": "value",
  "snake_case": true
}
```
4.2 Quy tắc

JSON luôn đặt trong code block ba dấu ```json

KHÔNG lẫn markdown vào JSON

Dùng snake_case cho toàn bộ keys

Không viết comment trong JSON

Sau khi kết thúc JSON phải xuống dòng

Không viết chữ, tiêu đề hay markdown ở cùng dòng với dấu kết thúc ```

5. Quy tắc viết bảng (TABLE)

Dùng format GitHub chuẩn:

| Hạng mục     | Orion  | Minh Trí | Ghi chú |
|--------------|------- |----------|---------|
| Kiểm tra ảnh |   ✔️  |    ✔️    |   OK    |


Quy tắc thêm:

Căn trái toàn bộ

Không dùng icon lạ ngoài ✔️ ✖️ ⚠️

Không trộn nhiều style chữ khác nhau

Không dùng màu

Không merge ô

6. Quy tắc viết Logic

Mỗi bước là 1 bullet (*)

Không viết inline JSON trong logic

Nếu có điều kiện IF/ELSE phải viết theo mẫu:

**IF:** ảnh quá mờ  
→ **THEN:** valid = false, reasons = ["E00-02"]

7. Quy tắc viết Workflow

Dùng định dạng liệt kê:

Nhận ảnh từ API

Chạy MODULE_01

Chạy MODULE_02

Xuất kết quả về API

Không viết lẫn JSON hoặc bảng vào phần Workflow.

8. Quy tắc KPI

KPI phải gồm chỉ số định lượng
Ví dụ:

Accuracy ≥ 85%
Blur-threshold ≤ 0.35

Không ghi KPI cảm tính.

9. Quy tắc RESPONSIBLE

Chỉ định đúng 3 nhóm:

Orion – Kiến trúc & chuẩn hệ thống

Minh Trí – QA / Validation

Trí Tâm – Implementation (Coding)

Không ghi tên người khác.

10. Notes

Phần này được phép linh hoạt nhưng phải tuân thủ:

Không viết JSON

Không ghi code chạy

Chỉ ghi mô tả, chú ý, edge-cases

11. AUTO RULES (DÙNG CHO KIỂM TRA TỰ ĐỘNG)

Bất kỳ TaskLoader nào không đạt đúng tiêu chí sau sẽ bị đánh dấu ❌ để Trí Tâm không triển khai:

Không có đủ 10 mục → ❌

JSON không đặt trong code block → ❌

JSON lẫn markdown → ❌

Không snake_case → ❌

Logic không liệt kê → ❌

KPI không có số → ❌

Bảng không đúng format GitHub → ❌

Có icon lạ/màu sắc → ❌

Workflow không theo trình tự → ❌

12. Summary cho 4V10 – 100V10

Nhờ bộ AUTO_RULES này:

4V10 hoạt động thống nhất → không xung đột

100V10 tương lai đọc TaskLoader vẫn hiểu đúng

Tăng tuổi thọ hệ AI (ít phải reload lại mô hình)

Hiệu suất xây dựng tài liệu tăng 300–500%

Tránh sai format khi đẩy lên GitHub

# AUTO_TASKLOADER_RULES  
Quy tắc tự động áp dụng cho toàn bộ TaskLoader trong hệ V10.

---

## 1. Purpose
Định nghĩa chuẩn viết, chuẩn trình bày và chuẩn kỹ thuật cho mọi TaskLoader, đảm bảo:

- Dễ đọc
- Dễ copy lên GitHub không lỗi
- Dễ convert sang code cho Trí Tâm
- Dễ kiểm thử cho Minh Trí
- Đồng nhất cho 4V10 → 100V10

---

## 2. Scope
Áp dụng cho tất cả các file:

- TaskLoader_XX_*.md  
- Phase Execution  
- Master Overview  
- Tài liệu kỹ thuật Engine V10

---

## 3. Cấu trúc bắt buộc của một file TaskLoader
Tất cả TaskLoader phải theo thứ tự sau:

1. Header  
2. Purpose  
3. Scope  
4. Input  
5. Output  
6. Logic  
7. Workflow  
8. KPI  
9. Responsible  
10. Notes  

---

## 4. Chuẩn viết JSON

### 4.1 Ví dụ JSON CHUẨN
```json
{
  "key": "value",
  "snake_case": true
}
```
**4.2 Quy tắc**

JSON luôn nằm trong code block:
```json … ```

Không lẫn markdown vào JSON

Dùng snake_case

Không comment trong JSON

Sau khi đóng block JSON → xuống dòng một hàng trống

Không viết tiêu đề/markdown ở cùng dòng với dấu đóng ```

**5. Chuẩn trình bày bảng (TABLE)**

Ví dụ bảng đúng chuẩn GitHub:

| Hạng mục     | Orion | Minh Trí | Ghi chú |
|--------------|--------|----------|---------|
| Kiểm tra ảnh | ✔️      | ✔️        | OK      |


Quy tắc:

Căn trái toàn bộ

Không dùng màu

Không dùng icon lạ (chỉ ✔️ ✖️ ⚠️)

Không merge ô

Không trộn kiểu chữ khác nhau

**6. Chuẩn viết Logic**

Logic chi tiết phải liệt kê theo bullet:

Mỗi bước một dòng

Không viết inline JSON trong logic

Nếu có điều kiện:

**IF:** ảnh quá mờ  
→ **THEN:** valid = false, reason = ["E00-02"]

**7. Chuẩn viết Workflow
**
Viết theo danh sách có số:

1. Nhận input ảnh  
2. Chạy MODULE_01  
3. Chạy MODULE_02  
4. Trả kết quả  


Không chen JSON hoặc bảng vào phần này.

**8. KPI
**
Chỉ dùng chỉ số định lượng:

Accuracy ≥ 85%

Blur_score ≤ 0.35

Không dùng KPI cảm tính.

**9. Responsible
**
Ba vai cố định:

Orion – Kiến trúc & format chuẩn

Minh Trí – QA / Validation

Trí Tâm – Implementation

Không ghi tên cá nhân khác.

10. Notes

Chỉ dùng để ghi chú — không chứa code / JSON / bảng.

11. Auto Rules (dùng để tự động kiểm tra TaskLoader)

Một TaskLoader được đánh dấu ❌ lỗi nếu phạm bất kỳ quy tắc nào sau:

Thiếu 10 mục cấu trúc

JSON không nằm trong code block

Lẫn markdown vào JSON

Không dùng snake_case

Logic không tách từng bước

Workflow không có thứ tự số

KPI không định lượng

Bảng sai format GitHub

Dùng màu hoặc icon lạ

Viết markdown ngay sát dấu đóng JSON

12. Kết luận

Chuẩn này giúp:

4V10 thống nhất tư duy

Minh Trí kiểm thử nhanh hơn

Trí Tâm convert sang code không sai ý

Orion giữ được tuổi thọ dài (ít reload lại mô hình)

Nhân rộng 4V10 → 100V10 không đổ vỡ

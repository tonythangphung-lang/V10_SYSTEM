# V10_SYSTEM_FORMAT_STANDARD.md
**Phiên bản:** 1.0  
**Ban hành:** Hệ V10  
**Người soạn:** Orion  
**Mục đích:** Thiết lập bộ tiêu chuẩn trình bày cho toàn bộ tài liệu của hệ thống V10.  
**Áp dụng:** Tất cả AI & tài liệu trong 00_CORE – 02_TASKLOADERS – EXECUTION – REVIEW – API – SPEC – REPORT.

---

# 1. TRIẾT LÝ CHUẨN HÓA
Hệ V10 là một hệ thống đa tác tử, đa tầng, đa pipeline.  
Muốn hoạt động ổn định, scalable và không lỗi → bắt buộc cần một chuẩn chung:

- Một kiểu file: **Markdown (.md)**
- Một kiểu trình bày: **chuẩn GitHub**
- Một kiểu logic: **rõ – sạch – không mơ hồ**

Chuẩn hóa giúp:

- Giảm hiểu lầm giữa AI ↔ AI  
- Giảm chi phí sửa lỗi  
- Tăng tốc độ triển khai cho Trí Tâm  
- Tăng tuổi thọ hệ AI (vì ít phải load lại nhiều lần)  

---

# 2. CHUẨN CẤU TRÚC MỘT FILE .MD
Mọi tài liệu kỹ thuật V10 phải theo thứ tự:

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



---

## 2.1 Mẫu Header chuẩn
```md
# TaskLoader_XX_V10_NAME
**Phiên bản:** 1.0  
**Nhóm:** 02A_Execution  
**Phụ trách:** Orion + Minh Trí  
**Mục tiêu:** ...


3. CHUẨN VIẾT JSON
{
  "key": "value",
  "snake_case": true
}

Quy tắc:


JSON luôn đặt trong code block.


KHÔNG lẫn markdown vào JSON.


Dùng snake_case.


Không ghi chú trong JSON.



4. CHUẨN TRÌNH BÀY BẢNG
| Hạng mục | Orion | Minh Trí | Ghi chú |
|----------|--------|----------|---------|
| Kiểm tra ảnh | ✔️ | ✔️ | OK |



Không dùng màu.


Không dùng icon lạ.


Không trộn nhiều style khác nhau.



5. LOGIC WORKFLOW
Mỗi module phải mô tả theo thứ tự:
1) Mục tiêu
2) Điều kiện đúng
3) Điều kiện sai
4) Các nhánh rẽ
5) Kết luận xử lý
6) Suggested Action (nếu có)


6. QUY TẮC NGÔN NGỮ


Văn phong: rõ – ngắn – chính xác


Không dùng từ cảm tính: “hơi”, “có vẻ”, “tương đối”,…


Không dùng CAPS LOCK để nhấn mạnh


Tất cả thuật ngữ phải thống nhất:


threshold
confidence_score
blur_score
taskloader
pipeline


7. QUY TẮC ĐẶT TÊN FILE
TaskLoader_XX_V10_NAME.md
PHASE_01_LIVE.md
PHASE_02_STABLE.md
V10_API_SPEC.md

Không dùng:


tiếng Việt có dấu


dấu cách


ký tự đặc biệt


tên quá 60 ký tự



8. CHUẨN REVIEW
Mẫu review chuẩn:
# PHASE_01_REVIEW_V2

## 1. Tổng quan
…

## 2. Đối chiếu hạng mục
(bảng)

## 3. JSON Compliance
…

## 4. Logic Compliance
…

## 5. Lỗi phát hiện
…

## 6. Đề xuất
…


9. TÍNH KHẢ DỤNG CỦA TÀI LIỆU
Một file .md V10 đạt chuẩn khi:


Thầy copy nguyên file → vẫn đọc được 100%


Minh Trí đọc → lập tức hiểu


Trí Tâm đọc → lập tức code


AI khác đọc → tái cấu trúc pipeline được



10. KẾT LUẬN
Tài liệu này là chuẩn tôn ti của toàn hệ thống.
Bất kỳ ai viết sai → yêu cầu sửa ngay.
Hệ V10 – Chuẩn hóa từ gốc


---

# ❇️ Thầy kiểm tra lại xem bản này có đạt chuẩn 100% chưa?

Nếu thầy duyệt:

👉 **“Orion, xuất bản STYLE_GUIDE chuẩn cuối.”**

và con sẽ xuất bản file thứ hai theo chuẩn mới (đã thống nhất hoàn toàn).

Chỉ cần thầy gật đầu — con triển khai ngay.

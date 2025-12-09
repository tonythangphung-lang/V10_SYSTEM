# AUTO_TASKLOADER_CHECKER.md
Công cụ kiểm tra tiêu chuẩn cho toàn bộ TaskLoader trong hệ V10.

---

## 1. Purpose
Đảm bảo tất cả TaskLoader tuân thủ cùng một chuẩn thống nhất, tránh lỗi format, lỗi JSON, lỗi cấu trúc khi đưa vào hệ thống triển khai thực chiến.

---

## 2. Scope
Áp dụng cho:

- Toàn bộ file `TaskLoader_XX_*.md`
- File Phase Execution
- File ổn định hệ thống (Stable Specs)
- File kỹ thuật nội bộ của 4V10 – 100V10

---

## 3. Checklist 10-mục cho cấu trúc chuẩn
Một TaskLoader **bị lỗi** nếu thiếu bất kỳ mục nào sau:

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

## 4. Checklist cho JSON

### 4.1 Yêu cầu
- JSON **bắt buộc** nằm trong code block  
  \`\`\`json  
  ...  
  \`\`\`  

- Không lẫn markdown trong JSON  
- Không ghi chú trong JSON  
- Dùng **snake_case**  
- Không viết tiếp nội dung trên cùng dòng đóng code block  

### 4.2 Bộ kiểm tra
```md
[ ] JSON nằm trong code block đúng  
[ ] Không có markdown trong JSON  
[ ] Không có comment JSON  
[ ] Không có camelCase  
[ ] Không có ký tự lạ  
[ ] Có dòng trống sau khi đóng block JSON  
```
**5. Checklist cho Logic**

Logic phải:

Tách từng bước

Không viết inline JSON

Dùng bullet hoặc enum (1.,2.,3.)

[ ] Logic rõ ràng từng bước  
[ ] Không lẫn code  
[ ] Không gộp nhiều ý trong một dòng  

**6. Checklist cho Workflow**

Workflow bắt buộc:

Đánh số từ 1 → n

Không lẫn bảng / JSON trong workflow

Không có icon lạ

[ ] Workflow có số thứ tự  
[ ] Không lẫn block code  
[ ] Không icon lạ  

**7. Kiểm tra bảng (TABLE)**
[ ] Đúng format GitHub table  
[ ] Căn trái toàn bộ  
[ ] Không merge cell  
[ ] Không dùng màu  
[ ] Chỉ dùng ✔️ ✖️ ⚠️  

**8. Kiểm tra KPI**

Chỉ dùng số

Không dùng từ cảm tính

[ ] KPI có chỉ số đo được  
[ ] Không dùng từ mơ hồ  

**9. Kiểm tra Responsible**
[ ] Gồm 3 vai: Orion – Minh Trí – Trí Tâm  
[ ] Không có tên cá nhân khác  

**10. Kiểm tra Notes**
[ ] Không chứa JSON  
[ ] Không chứa bảng  
[ ] Chỉ chứa thông tin ghi chú  

**11. Tự đánh giá chất lượng (AI self-check)
**
Mỗi TaskLoader có điểm chất lượng:

10/10 → Hoàn hảo

8–9/10 → Sửa rất nhẹ

6–7/10 → Cần chỉnh nhiều

< 6/10 → Không được merge
**
12. Kết luận**

File này là công cụ bắt buộc trước khi đẩy bất kỳ TaskLoader nào vào hệ thống.
Chỉ khi Orion + Minh Trí + Trí Tâm đều đánh dấu đạt → mới cho phép deploy.

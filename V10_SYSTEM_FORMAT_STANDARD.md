# V10 – SYSTEM STYLE GUIDE  
**Version:** 1.0  
**Owner:** V10 System  
**Purpose:** Chuẩn hóa cách viết tài liệu cho toàn bộ 02A – 02B – 02C  
---

# 1. NGUYÊN TẮC CHUNG
- Tất cả tài liệu phải thống nhất format.  
- Ưu tiên rõ ràng, ít style, tránh lạm dụng icon.  
- Không có tên cá nhân trong tài liệu chuẩn.

---

# 2. CẤU TRÚC CHUẨN CỦA MỘT FILE .MD
Một file chuẩn V10 bao gồm thứ tự sau:

1. **Header**  
2. **Purpose**  
3. **Scope**  
4. **Input (JSON)**  
5. **Output (JSON)**  
6. **Logic**  
7. **Workflow**  
8. **KPI**  
9. **Responsible**  
10. **Notes**

---

# 3. CHUẨN VIẾT JSON

### 3.1 Ví dụ JSON chuẩn:
```json
{
  "key": "value",
  "snake_case": true
}

*(Con đã đóng block này đúng chuẩn để không nuốt markdown phía sau)*

```md
### 3.2 Quy tắc
- JSON luôn đặt trong code block.  
- KHÔNG lẫn markdown vào JSON.  
- Dùng **snake_case** cho toàn bộ keys.  
- Không viết comment trong JSON.

---

# 4. CHUẨN TRÌNH BÀY BẢNG (TABLE)

Ví dụ bảng chuẩn GitHub:

| Hạng mục      | Orion | Minh Trí | Ghi chú |
|---------------|-------|----------|---------|
| Kiểm tra ảnh  | ✔️    | ✔️       | OK      |
| Độ mờ         | ✔️    | ⚠️       | cần giá trị mờ |

Quy tắc:
- Không dùng màu.  
- Không dùng icon lạ (chỉ dùng ✔️, ⚠️, ❌).  
- Không trộn style khác nhau.  
- Luôn căn trái.

---

# 5. CHUẨN VIẾT LOGIC
- Đánh số rõ ràng 1.1 — 1.2 — 1.3  
- Tránh mô tả dài dòng.  
- Chỉ mô tả logic có thể lập trình được.

---

# 6. CHUẨN VIẾT WORKFLOW
Dùng tiến trình dạng:

1. Receive input  
2. Validate  
3. Process  
4. Generate output  
5. Return to system  

---

# 7. CHUẨN TÊN FILE & THƯ MỤC

### 7.1 Folder:
- `00_CORE/…`
- `02A_EXECUTION_PHASE_01_LIVE/…`
- `02_TASKLOADERS/…`

### 7.2 File  
`TaskLoader_00_V10_IMAGE_VALIDATION.md`  
`PHASE01_ORION_REVIEW_V2.md`

Không dùng tiếng Việt trong tên file.

---

# 8. CHUẨN KÝ HIỆU
- TRUE/FALSE (viết hoa)  
- Snake_case cho API  
- CamelCase cho tên module code  

---

# 9. NOTES
- Tất cả file 02A – 02B – 02C phải tuân thủ tuyệt đối.  
- Bất kỳ file nào sai format → trả về Orion để sửa ngay.  

---

# END

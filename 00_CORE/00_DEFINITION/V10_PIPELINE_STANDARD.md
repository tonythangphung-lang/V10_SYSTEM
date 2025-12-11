# V10 PIPELINE STANDARD
## Chuẩn hóa quy trình từ ảnh → báo cáo
## Minh Trí – QA Lead

---

# 1. TỔNG QUAN
Pipeline chuẩn gồm 7 bước:

1. **IMAGE VALIDATION** (lọc ảnh sai mục đích)
2. **OCR**
3. **CROP / LINE SEGMENT**
4. **FORMULA PARSER**
5. **REASONING ENGINE**
6. **ASSESSMENT ENGINE**
7. **TEACHER_FEEDBACK_GENERATOR**

Mỗi bước do 1 V10 phụ trách.

---

# 2. MÔ TẢ CHI TIẾT MỖI BƯỚC

### 2.1 IMAGE VALIDATION
- Phát hiện ảnh không phải bài toán  
- Ảnh phong cảnh / meme / tài liệu khác  
- Thông báo HS: “Con gửi nhầm ảnh bài làm rồi!”  
- Chỉ khi **PASS** mới qua OCR  

---

### 2.2 OCR ENGINE
Chuẩn đầu ra:

```json
{
  "lines":[
    {"bbox":[], "text": "2x + 3 = 11"},
    {"bbox":[], "text": "x = 4"}
  ]
}


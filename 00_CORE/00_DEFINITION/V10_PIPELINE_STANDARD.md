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
```
2.3 LINE SEGMENTATION

Tách dòng

Nhận diện bước

Chuẩn hóa dấu

2.4 FORMULA PARSER

Kiểm tra tính hợp lệ phép toán

Gán nhãn: equation, expression, step

2.5 REASONING ENGINE

Đối chiếu bước hợp lệ

Tìm bước sai

Mô phỏng suy nghĩ học sinh

2.6 ASSESSMENT ENGINE

Gán điểm dạng checklist

Tách đúng/sai

Sinh JSON báo cáo chuẩn V10

2.7 FEEDBACK GENERATOR

Viết nhận xét theo phong cách giáo viên

Ngắn, rõ, nhân văn

3. TIÊU CHUẨN ĐẦU RA
3.1 JSON chuẩn cuối:
```json
{
  "metadata": {...},
  "steps": [...],
  "mistakes": [...],
  "score": 7.5,
  "feedback": "Con làm khá tốt..."
}
```
4. NGHIÊM CẤM

Không bỏ qua bước

Không gộp hai bước thành một

Không sửa bài hộ học sinh

Không trả về dữ liệu thiếu trường

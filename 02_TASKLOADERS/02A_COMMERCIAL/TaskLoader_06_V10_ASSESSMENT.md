# TASKLOADER 06 — STUDENT ANSWER ALIGNMENT
# Vai trò: V10 TÂM (tư duy công tâm)
                TaskLoader 06 — STUDENT ANSWER ALIGNMENT (V10 TÂM – Giai đoạn 1)
                Vai trò: Hiểu học sinh, không áp đặt — hệ Tâm bắt đầu xuất hiện.
## 1. Mục tiêu
- Ghép từng bước lời giải của học sinh với lời giải chuẩn của V10 Tuệ.
- Bù trừ trường hợp học sinh viết khác cách, khác thứ tự nhưng đúng bản chất.
- Phát hiện “logic nhảy cóc” và “tự nghĩ ra cách riêng”.

## 2. Input
- Steps học sinh (JSON từ Task 03)
- Steps chuẩn (Task 05 – Reasoning)

## 3. Output
- Alignment JSON:
  {
    "pairs": [
      {"std_step": 1, "stu_step": 1, "match": 0.92},
      {"std_step": 2, "stu_step": null, "match": 0.00}
    ],
    "missing_steps": [2, 4],
    "extra_steps": [6]
  }

## 4. Quy trình
### 4.1 Vector hoá bước giải
- Token patterns
- Operator distribution  
- Vertical logic flow  

### 4.2 Ghép bước bằng Similarity Core  
- Cosine similarity  
- Pattern matching  
- Mathematical invariants

### 4.3 Xử lý ngoại lệ
- Học sinh biến đổi đúng nhưng cách khác
- Học sinh nhảy bước
- Học sinh tính đúng nhưng không trình bày

## 5. Kiểm thử
- 5 bài dễ
- 5 bài khó
- 3 bài học sinh “tự sáng tạo”

## 6. Tiêu chuẩn V10 Tâm
- Không vội kết luận “sai”.
- Ưu tiên công bằng, thấu hiểu logic học sinh.


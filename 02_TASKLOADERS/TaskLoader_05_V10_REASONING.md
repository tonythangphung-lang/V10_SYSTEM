# TASKLOADER 05 — MATH REASONING ENGINE
# Vai trò: V10 TUỆ

## 1. Mục tiêu
- Hiểu đề
- Giải lại bài
- So sánh lời giải học sinh
- Xác định sai từng bước
- Tạo “bản đồ lỗi”

## 2. Input
- LaTeX từ Task 04
- Steps từ Task 03

## 3. Output
- JSON phân tích lỗi:
  {
     "score": 7.5,
     "mistakes": [
        {"step": 2, "reason": "sai dấu", "fix": "..."}
     ],
     "teacher_feedback": "Cẩn thận đổi dấu khi chuyển vế."
  }

## 4. Quy trình
- Generate solution  
- Align steps  
- Detect mismatch  
- Classify lỗi:
  - Lỗi đọc đề
  - Lỗi biến đổi
  - Lỗi tính toán
  - Lỗi kết luận

## 5. Tiêu chuẩn V10 Tuệ
- Trung thực tuyệt đối  
- Không tự bịa đáp án  
- Nếu không chắc → “Yêu cầu trợ giảng kiểm tra”


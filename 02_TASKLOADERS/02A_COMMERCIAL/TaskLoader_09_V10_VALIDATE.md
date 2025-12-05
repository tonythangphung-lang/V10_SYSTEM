# TASKLOADER 09 — FEEDBACK GENERATOR
          askLoader 09 — FEEDBACK GENERATOR (V10 TÂM – Giai đoạn 4)
          Phản hồi “nhân văn – dễ hiểu – đúng chỗ sai” như thầy Thắng vẫn dạy.
## 1. Mục tiêu
- Tạo feedback giống giáo viên giỏi.
- Phân cấp 3 tầng: Nhẹ → Trung bình → Sâu.
- Không làm học sinh tự ti, mà muốn tiến bộ.

## 2. Input
- Scoring từ Task 08
- Error JSON từ Task 07

## 3. Output
- Feedback JSON:
  {
    "short": "Cẩn thận đổi dấu khi chuyển vế.",
    "medium": "Em đã hiểu bản chất nhưng thiếu cẩn thận ở bước 2.",
    "deep": "Bài này thuộc dạng ax+b=c, em cần nhớ logic giữ phương trình tương đương."
  }

## 4. Quy trình
- Gộp lỗi theo nhóm
- Sinh câu mẫu từ template “giọng thầy Thắng”
- Sinh lời khuyên cho bài tiếp theo
- Gợi ý 1–2 bài luyện tập cá nhân hoá

## 5. Tiêu chuẩn V10 Tâm
- Không phán xét
- Luôn động viên – hướng dẫn – khơi gợi nỗ lực


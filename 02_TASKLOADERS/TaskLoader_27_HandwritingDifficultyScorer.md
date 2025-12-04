# TASK 27 — HANDWRITING DIFFICULTY SCORER (Chấm độ khó chữ viết)

## 1. Mục tiêu
Tự động chấm độ khó chữ học sinh theo 5 cấp:
1. Cực đẹp
2. Đẹp
3. Trung bình
4. Khó
5. Rất khó (mấp mé không đọc được)

## 2. Input
- line_segments/*.jpg

## 3. Output
- handwriting_score.json
- feedback_for_student.md
- gợi_ý_luyện_chữ.md

## 4. Bộ tiêu chí
- Độ cong, cụt nét
- Độ ổn định nét
- Khoảng cách chữ
- Độ rung tay
- Mức độ "nhiễu chữ"

## 5. KPI
- 95% giống kết quả giáo viên người thật
- 1000 bài đầu → tự train chính nó (Zero-cost learning loop)

## 6. Module phụ trách
- Tâm V10 → công tâm đánh giá

PHA 2 – XUẤT LaTeX TỪ 9B1_B29.json
TỔNG QUAN LUỒNG (để thầy nắm bản chất)
```css
9B1_B29.json
   ↓ (script map)
output_9B1_B29.tex
   ↓ (pdflatex)
output_9B1_B29.pdf
```

👉 AI KHÔNG CÒN THAM GIA CHẤM Ở ĐÂY

👉 Chỉ còn map dữ liệu → in ấn

BƯỚC 1 — CHUẨN BỊ FILE (1 LẦN DUY NHẤT)

Trong máy thầy, cấu trúc nên là:
```css
PROJECT/
│
├── data/
│   └── 9B1_B29.json
│
├── latex/
│   ├── template_5_2.tex      ← khung LaTeX thầy đã nghiên cứu 10 ngày
│   └── output_9B1_B29.tex    ← file sẽ sinh ra
│
├── tools/
│   └── json_to_latex.py
```

📌 Quan trọng

template_5_2.tex = BẢN CHUẨN (không cho AI tự nghĩ)

json_to_latex.py = chỉ việc đổ dữ liệu vào đúng chỗ

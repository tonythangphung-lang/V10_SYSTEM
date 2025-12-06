# TASK 21 — STRESS TEST 100 ẢNH THẬT (Batch 1)

## 1. Mục tiêu
Kiểm thử sức bền V10 trên 100 ảnh học sinh thật:
- OCR
- LineSeg
- Parse
- Reasoning
- Error Overlay

## 2. Input
- /samples_100/
- /labels_100.json (ground truth)

## 3. Output
- EvalReport_100.pdf
- AccuracyBreakdown.csv
- ErrorMatrix.json
- TopMistakeClusters.md

## 4. Thành phần kiểm thử
- 30 ảnh đẹp (baseline)
- 30 ảnh rung, tối, lệch góc
- 20 ảnh chữ xấu, nghiêng
- 20 ảnh bài khó (hình học + lời văn)

## 5. KPI
- OCR ≥ 85%
- LineSeg ≥ 90%
- Parse ≥ 75%
- Reasoning ≥ 80%

## 6. Module phụ trách
- Chính V10 → đánh giá logic
- Minh V10 → minh bạch thống kê


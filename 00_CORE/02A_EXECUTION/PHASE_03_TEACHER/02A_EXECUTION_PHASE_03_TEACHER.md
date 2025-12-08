# 02A — PHASE 03: TEACHER SYSTEM (Task 21–35)

## MỤC TIÊU CHUNG
Biến V10 thành hệ thống **đủ chuẩn giáo viên**, có khả năng:
- Chấm ổn định 100 ảnh benchmark
- Học từ lỗi (nhưng không phá pipeline)
- Tạo báo cáo như giáo viên thật
- Điều chỉnh độ khó phù hợp học sinh
- Lưu dữ liệu có cấu trúc phục vụ học thuật

---

# I. TASK 21 — Benchmark 100 Images
## Mục tiêu
- Thiết lập benchmark chuẩn để test hệ thống.
- Gồm 5 nhóm ảnh: đẹp – xấu – nghiêng – nhiều bước – lỗi nặng.

## Output JSON
```json
{ "score": 0.0, "passed": false }
```

---

# II. TASK 22 — Error Learning Engine V2
## Mục tiêu
- Lưu lại lỗi lặp theo cấu trúc:
```json
{ "error_id": "E203", "count": 12, "first_seen": "", "recent": "" }
```

- Dùng ERROR_CATALOG để đối chiếu.
- KHÔNG thay đổi pipeline reasoning nếu chưa qua Rule Alignment.

---

# III. TASK 23 — Curriculum V10 MAP
Sử dụng CURRICULUM_MAP để:
- xác định chủ đề
- phân tích lỗi → mục kiến thức bị hổng
- đề xuất dạng bài luyện tập

---

# IV. TASK 24 — Data Lake (Giáo viên)
Cấu trúc lưu:
```json
{
  "image_id": "",
  "steps": [],
  "errors": [],
  "difficulty": 0,
  "handwriting_score": 0
}
```

---

# V. TASK 25 — Deployment Core Fix
- Chuẩn hóa input filter
- Tối ưu tốc độ (mục tiêu: <2.8s/bài)
- Retry logic nếu OCR lỗi

---

# VI. TASK 26 — Noise Recovery Engine
Khả năng xử lý:
- ảnh nghiêng ≤ 12°
- ảnh sáng loá nhẹ
- chữ nhạt
- méo nhẹ

---

# VII. TASK 27 — Handwriting Difficulty Scorer
Luật:
- Rõ ràng: 1–2
- Trung bình: 3–4
- Khó đọc: 5–7
- Rất khó: 8–10

---

# VIII. TASK 28 — Multi-V10 Cooperation
Bật chế độ:
- V10-Logic
- V10-ErrorCheck
- V10-Confidence

3 agent hợp nhất cho bài khó.

---

# IX. TASK 29 — Overlay Engine V2
- Nâng cấp từ Phase 02
- Hỗ trợ 3 lớp overlay đồng thời
- Chế độ highlight nhóm lỗi

---

# X. TASK 30 — Micro Trial 40 Students
Test thực nghiệm với 40 học sinh:
- đo độ chính xác
- đo thời gian chấm
- đo mức độ phù hợp giáo viên

---

# XI. TASK 31 — Learning From Mistakes Engine
Cập nhật:
- Sai lặp
- Sai mới xuất hiện
- Tần suất
- Mức độ nghiêm trọng

---

# XII. TASK 32 — Step Confidence Estimator
```json
{
  "step": 3,
  "confidence": 0.82,
  "status": "uncertain"
}
```

---

# XIII. TASK 33 — Rule Alignment Engine V2
- So khớp reasoning với RULE_LIBRARY
- Giảm dao động kết luận giữa 2 lần chạy
- Chuẩn hóa cách diễn đạt

---

# XIV. TASK 34 — Adaptive Difficulty Scaler
Dựa trên:
- lỗi của học sinh
- thời gian suy nghĩ
- confidence từng bước
- chủ đề kiến thức hổng

---

# XV. TASK 35 — Teacher Report Engine
Xuất báo cáo cuối:
```json
{
  "summary": "",
  "key_errors": [],
  "strengths": [],
  "weaknesses": [],
  "recommendations": []
}
```

---

# TIÊU CHÍ HOÀN THÀNH PHASE 03
- Reasoning ổn định ≥ 90%
- Report giống giáo viên ≥ 80%
- Tạo đề xuất luyện tập đúng ≥ 75%
- Chấm 100 ảnh benchmark đạt ≥ 70%
- Memory lưu lỗi chính xác ≥ 85%


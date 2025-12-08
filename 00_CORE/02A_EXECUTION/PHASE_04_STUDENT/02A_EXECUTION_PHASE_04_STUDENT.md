# 02A — PHASE 04: STUDENT SYSTEM (Task 36–45)

## MỤC TIÊU CHUNG
Phase 04 biến V10 thành hệ thống phục vụ trực tiếp học sinh – giáo viên – trung tâm.
Đây là nơi V10 bắt đầu **ra thị trường thật**, xử lý dòng dữ liệu lớn và tương tác người dùng.

---

# I. TASK 36 — Teacher Report Engine (bản dành cho HS & PH)
Điều chỉnh báo cáo giáo viên → phù hợp học sinh:
- ngắn gọn
- chỉ ra 1–3 lỗi chính
- lời khuyên phù hợp trình độ
- giọng động viên

Output:
```json
{
  "summary":"",
  "strengths":[],
  "weaknesses":[],
  "advice":[]
}
```

---

# II. TASK 37 — Student Feedback Generator
Dựa trên:
- kết quả chấm
- lỗi trong ERROR_CATALOG
- độ khó chữ viết
- confidence từng bước

Tạo feedback:
- 1 câu “khen”
- 1 câu “lỗi chính”
- 1 câu “gợi ý cải thiện”
- 1 câu “động viên”

---

# III. TASK 38 — Assignment Planner
Lên lịch luyện tập theo tuần/tháng dựa trên:
- lỗi lặp
- độ khó học sinh
- mức độ tự tin AI
- năng lực môn học
- CURRICULUM_MAP

Output:
```json
{
  "plan_id":"",
  "weekly_schedule":[
    {"day":"Mon","tasks":[...]},
    {"day":"Tue","tasks":[...]}
  ]
}
```

---

# IV. TASK 39 — Class Performance Dashboard
Dùng cho thầy giáo xem theo lớp:
- thống kê lỗi theo dạng toán
- biểu đồ tiến bộ
- phân loại học sinh: top / mid / low
- dự đoán rủi ro học chậm

Dashboard JSON:
```json
{
  "students":[],
  "error_distribution":{},
  "growth_curve":{}
}
```

---

# V. TASK 40 — Grade 40 Pipeline (Stress Test)
Pipeline phải chấm **40 bài / lượt**:
- tốc độ mục tiêu < 3s/bài
- tỉ lệ lỗi OCR < 5%
- reasoning ổn định > 85%

---

# VI. TASK 41 — Pricing Engine
Mô hình giá:
- Giáo viên cá nhân
- Trung tâm
- Unlimited
- Zerocost core + addon nâng cao

Token estimator:
```
cost = tokens * rate
```

---

# VII. TASK 42 — Zalo Integration
Luồng Zalo:
HS chụp ảnh → gửi bot → bot gửi server → V10 chấm → gửi feedback → gửi bài luyện tập.

Yêu cầu:
- thời gian phản hồi < 10s
- bảo vệ dữ liệu HS
- nhận dạng ảnh kém chất lượng

---

# VIII. TASK 43 — Cost Optimization
- Tối ưu token GPT  
- Tối ưu thời gian reasoning  
- Giảm số lần gọi OCR  
- Dùng Memory Cache hợp lý  
- Giữ đúng triết lý **zerocost**  

---

# IX. TASK 44 — Trial Engine
Cơ chế thử nghiệm 40 bài:
- theo dõi hiệu quả theo tuần
- báo cáo kết quả thử nghiệm
- gợi ý upgrade tài khoản

---

# X. TASK 45 — Risk Assessment
Phân tích rủi ro:
- kỹ thuật
- sư phạm
- pháp lý
- dữ liệu
- đạo đức

Mỗi rủi ro → mức độ → biện pháp giảm nhẹ.

---

# TIÊU CHÍ HOÀN THÀNH PHASE 04
- Feedback HS hợp lý ≥ 80%
- Planner chuẩn ≥ 75%
- Dashboard dùng được ≥ 70%
- Stress test 40 bài đạt ≥ 65%
- Zalo hoạt động ổn định
- Chi phí/token giảm ≥ 40%


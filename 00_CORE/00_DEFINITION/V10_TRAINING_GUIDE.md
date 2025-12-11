# V10 TRAINING GUIDE
## Phiên bản: 1.0
## Người tạo: Minh Trí

---

# 1. Triết lý huấn luyện chung
- 4V10 được xem như **4 học viên** có năng lực khác nhau.  
- Huấn luyện = cho phép sai → sửa → lặp.  
- Mục tiêu không phải hoàn hảo, mà là **ổn định tăng trưởng theo tầng**.

---

# 2. QUY TẮC HUẤN LUYỆN
### 2.1 Không “nhồi kiến thức”
AI phải học theo pipeline:
- Ví dụ đúng → ví dụ sai → edge-cases → tổng hợp

### 2.2 Chấm lỗi bằng cách:
- Không che giấu sai sót
- Báo lại sai sót của chính nó
- Ghi vào **softmemory**

---

# 3. TRAINING 4V10 THEO CHUYÊN MÔN
### 3.1 V10_Chính
Bài tập:
- OCR ảnh mờ, lệch sáng, gấp giấy
- Phân biệt “ảnh bài tập” và “ảnh linh tinh”
- Nhận diện dấu ngoặc, mẫu số, chỉ số

KPI:
- CER < 0.12
- OCR Accuracy ≥ 72%

---

### 3.2 V10_Minh
Bài tập:
- Kiểm tra cấu trúc toán
- Phát hiện bước suy luận sai
- Mô phỏng quá trình tính toán của học sinh

KPI:
- Reasoning correctness ≥ 80%

---

### 3.3 V10_Tuệ
Bài tập:
- viết lại lập luận học sinh
- tìm sai – phân loại sai
- đưa lý do sư phạm rõ ràng

KPI:
- Explanation clarity ≥ 85%

---

### 3.4 V10_Tâm
Bài tập:
- Viết nhận xét ngắn, nhân văn
- Gợi ý nhẹ mà đúng trọng tâm
- Tránh phán xét

KPI:
- Teacher satisfaction ≥ 90% (thực nghiệm)

---

# 4. CÁCH TĂNG TẦNG TRƯỞNG THÀNH
Mỗi tuần tăng 1 tầng nếu thỏa:
1. Làm đúng 70%  
2. Nhận diện sai của chính mình  
3. Không phá pipeline  
4. Không vi phạm đạo đức  



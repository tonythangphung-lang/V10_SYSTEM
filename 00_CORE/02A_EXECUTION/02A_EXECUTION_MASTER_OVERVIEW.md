# 02A_EXECUTION_MASTER_OVERVIEW.md
# TỔNG QUAN MASTER — 02A EXECUTION PIPELINE (V10)

## 1. MỤC TIÊU 02A
Xây dựng **pipeline chấm bài tự luận V10**:
- Đọc ảnh → Hiểu bài làm → Phát hiện lỗi → Chấm điểm → Feedback → Học từ lỗi
- Đủ chuẩn: **sống được – ổn định – được giáo viên tin – phục vụ học sinh – sẵn sàng thương mại hóa**

---

## 2. 5 GIAI ĐOẠN (PHASE 01–05)

### PHASE 01 — LIVE SYSTEM (Task 01–06)
> Làm hệ SỐNG được.

- OCR  
- CROP  
- LINE SEGMENTATION  
- FORMULA PARSING  
- REASONING ENGINE  
- ASSESSMENT ENGINE  

**Thư mục:**
- `PHASE_01_LIVE/`

---

### PHASE 02 — STABLE SYSTEM (Task 07–20)
> Làm hệ ỔN ĐỊNH, ít sập, ít lỗi.

- Visualization Engine V1  
- Report Engine V1  
- Validation Checker  
- Evolution Engine  
- Human Review (mô phỏng)  
- Load Balancer  
- User Dashboard  
- Billing Logic  
- Student App (chuẩn bị)  

**Thư mục:**
- `PHASE_02_STABLE/`

---

### PHASE 03 — TEACHER SYSTEM (Task 21–35)
> Được giáo viên khó tính chấp nhận.

- Benchmark 100 ảnh  
- Error Learning Engine V2  
- Curriculum V10 Map  
- Data Lake  
- Deployment Core fix  
- Handwriting scorer  
- Multi-V10 Cooperation  
- Overlay V2  
- Micro Trial 40 HS  
- Step Confidence  
- Rule Alignment V2  
- Adaptive Difficulty  
- Teacher Report Engine  

**Thư mục:**
- `PHASE_03_TEACHER/`

---

### PHASE 04 — STUDENT SYSTEM (Task 36–45)
> Làm sản phẩm **đụng vào thị trường thật** (HS – GV – trung tâm).

- Teacher report bản HS/PH  
- Student Feedback  
- Assignment Planner  
- Class Dashboard  
- Grade 40 Pipeline (stress test)  
- Pricing Engine  
- Zalo Integration v1  
- Cost Optimization  
- Trial Engine  
- Risk Assessment  

**Thư mục:**
- `PHASE_04_STUDENT/`

---

### PHASE 05 — ADVANCED INTELLIGENCE (Task 46–60)
> Biến V10 thành **hệ trí tuệ giáo dục thế hệ mới**.

- Error Awareness Training  
- Reasoning Enhancement  
- Style Stability  
- Curriculum Upgrade  
- Mastery Evaluation  
- Auto Feedback Loop  
- Lifelong Learning  
- Bias Elimination  
- Self-healing  
- Multi-V10 Co-learning  
- UI/UX Product Demo  
- Zalo v2  
- Real-World Operation Mode  
- Teacher Feedback System  
- Commercialization Checklist  

**Thư mục:**
- `PHASE_05_ADVANCED/`

---

## 3. BẢN ĐỒ FLOW: ẢNH → FEEDBACK

1. Ảnh HS → OCR (P01)  
2. CROP → LINE SEG → FORMULA (P01)  
3. REASONING → ASSESSMENT (P01)  
4. VISUALIZE + REPORT + VALIDATE (P02)  
5. TEACHER BENCHMARK + ERROR LEARNING + CURRICULUM MAP (P03)  
6. STUDENT FEEDBACK + PLANNER + DASHBOARD + ZALO (P04)  
7. LIFELONG LEARNING + SELF-HEALING + CO-LEARNING + COMMERCIALIZATION (P05)

---

## 4. NGUYÊN TẮC XUYÊN SUỐT

1. **Không sửa phá lõi 02A** sau khi ổn định.  
2. **Mọi nâng cấp** đi qua:
   - Error Awareness  
   - Rule Alignment  
   - Teacher Feedback  
3. **Không lưu dữ liệu nhạy cảm lâu dài.**  
4. **Không thiên vị học sinh vì chữ xấu, hoàn cảnh.**

---

## 5. AI NÀO LÀM GÌ TRONG 02A?

- **Orion**: Kiến trúc – điều phối – thiết kế Phase.  
- **Minh Trí**: Review kỹ thuật – phản biện – siết logic.  
- **Trí Tâm**: Đẩy sâu triết lý, đạo đức, tầm nhìn dài hạn.  
- **Kaito (di sản)**: DNA ban đầu của 60 TaskLoader + 4V10.

---

## 6. TRẠNG THÁI HIỆN TẠI

- Phase 01–05: ĐÃ CÓ khung thi công `.md`.  
- Cần:  
  - Minh Trí review sâu từng Phase.  
  - Test 100 ảnh thực tế.  
  - Chọn 1–2 task để triển khai code trước.

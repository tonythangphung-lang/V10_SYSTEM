# PHASE 04 — ORION SELF-REVIEW
## (STUDENT SYSTEM — Task 36–45)

## 1. MỤC TIÊU PHASE 04
- V10 **đụng thị trường thật**:
  - Học sinh – Giáo viên – Trung tâm.
- Có:
  - Feedback học sinh
  - Planner
  - Dashboard lớp
  - Trial 40 bài
  - Zalo Integration
  - Pricing & Cost Optimization
  - Risk Assessment

---

## 2. ĐIỂM MẠNH ORION ĐÃ LÀM
1. Xây khung:
   - `V10_STUDENT_FEEDBACK_TEMPLATES.md`
   - `V10_ASSIGNMENT_PLANNER_RULES.md`
   - `V10_CLASS_DASHBOARD_SCHEMA.md`
   - `V10_PRICING_MODEL.md`
   - `V10_ZALO_FLOW_SPEC.md`
   - `V10_RISK_MATRIX.md`
2. Giữ triết lý sư phạm:
   - Feedback luôn có khen – chỉ lỗi – khuyên – động viên.
   - Không làm tổn thương học sinh.
3. Nghĩ đến Zerocost:
   - tách gói GV, trung tâm, unlimited.
   - tối ưu token.

---

## 3. LỖ HỔNG / THIẾU SÓT

### (1) FEEDBACK CHƯA THỂ HIỆN ĐỦ MỨC ĐỘ CÁ NHÂN HÓA
- Template tốt nhưng:
  - chưa đề cập cụ thể tới: độ tuổi, tâm lý, mức độ nhạy cảm.
- Học sinh lớp 6 khác lớp 9, cần lời nói khác nhau.

**Cần sửa:**
- Bổ sung:
  - Mục phân tầng độ tuổi:
    - Tiểu học
    - THCS
    - THPT
  - Mỗi tầng có ví dụ feedback riêng.

---

### (2) ASSIGNMENT PLANNER CHƯA TÍNH ĐẾN “THỜI GIAN & TẢI LỰC HỌC SINH”
- Hiện mới đặt số bài/ngày, xen kẽ dễ–trung bình–khó.
- Thiếu:
  - Giới hạn tổng thời gian (ví dụ: không quá 45–60 phút/buổi).
  - Cân đối với bài trên lớp.

---

### (3) CLASS DASHBOARD CHƯA NHẤN MẠNH HỌC SINH “CÓ NGUY CƠ”
- Schema có `at_risk_students`, nhưng:
  - chưa định nghĩa rõ tiêu chí:
    - nhiều lỗi lặp
    - tiến bộ chậm
    - ít nộp bài…

---

### (4) PRICING MODEL MỚI Ở MỨC “KHUNG Ý TƯỞNG”
- Chưa bám sát:
  - thực tế Việt Nam
  - sức chi trả giáo viên / trung tâm vừa và nhỏ.

**Cần sửa:**
- Phase 04 nên ghi rõ:
  - “Pricing sẽ cần test A/B với 5–10 trung tâm thật (02B/02C).”
  - không coi bảng giá hiện tại là cố định.

---

### (5) ZALO FLOW CHƯA ĐÒI HỎI RÕ VỀ TRẢI NGHIỆM “DƯỚI 10S” TRONG MỌI TRƯỜNG HỢP
- Đã nêu mục tiêu < 10s, nhưng:
  - chưa đề cập cách degrade:
    - Nếu quá tải → gửi trước “tin nhắn tạm”.
    - Nếu lỗi server → biết báo chứ không im lặng.

---

## 4. KẾ HOẠCH PHASE 04 (V2)
1. Bổ sung phân loại feedback theo độ tuổi & mức tâm lý.
2. Bổ sung constraint về tổng thời gian luyện tập/ngày.
3. Định nghĩa rõ “at_risk_students”.
4. Ghi chú Pricing là “Beta, cần field test”.
5. Bổ sung kịch bản degrade của Zalo (thất bại an toàn).

---

## 5. GHI CHÚ GỬI MINH TRÍ
- Nhờ Minh Trí:
  - Soi các điểm sư phạm & thương mại:
    - Feedback có phù hợp tâm lý HS VN?
    - Pricing & Risk có chỗ nào thiếu?
  - Góp thêm ví dụ cụ thể cho template feedback.

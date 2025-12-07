# V10 BETA PLAN (v1.0)
### Lộ trình nâng cấp V10 từ bản Alpha → Beta, sẵn sàng triển khai cho giáo viên khó tính.

---

# 1. MỤC TIÊU BETA (TRONG 28 NGÀY)

1) Đạt **85% độ chính xác** trên 100 bài toán viết tay thật.  
2) Xử lý **5 dạng toán trọng tâm**:  
   - Chứng minh chia hết  
   - So sánh lũy thừa lớn  
   - Hình học (đồng quy – trung điểm – song song)  
   - Biểu thức đại số + điều kiện  
   - Rút gọn / biến đổi có tham số  
3) Phản hồi giống giáo viên: nhận xét – phân tích – gợi ý sửa sai.  
4) Tốc độ phân tích < 3 giây/bài.  
5) Chuẩn hóa bộ Rule Engine (MINH) phiên bản 1.2.

---

# 2. TỔNG QUAN KIẾN TRÚC V10 BETA

INPUT → Segmenter → Math Signal Extractor → Rule Engine →
Reasoning Engine (TUỆ) → Decision Layer (CHÍNH) → Feedback Layer (TÂM)

Ở bản Beta, 3 module được nâng cấp mạnh:

### ✔ SEGMENTER 2.0  
- Tách dòng ổn định hơn với chữ xấu  
- Nhận dạng "điểm neo" trong hình học (A, B, C, M, O…)  
- Tách cấu trúc luận chứng “Vì… nên… Do đó…”

### ✔ RULE ENGINE 1.2  
- Bộ RULE đầy đủ cho 5 dạng toán  
- Mỗi RULE gồm: dạng → điều kiện → sai thường gặp → cách sửa

### ✔ REASONING ENGINE 1.1  
(TUỆ + MINH)  
- Tự tái dựng lời giải chuẩn  
- So sánh 2 đường suy luận  
- Đánh trọng số sai lệch (Sai nhẹ / Sai logic / Sai bản chất)

---

# 3. LỘ TRÌNH 28 NGÀY

## Tuần 1 — Ổn định lõi logic
- Chuẩn hóa Segmenter  
- Xây RULE 1.2 cho 2 dạng: chia hết, lũy thừa  
- Test nội bộ: 20 bài → chỉnh sai

## Tuần 2 — Nâng cấp Real-World Engine
- Thêm 3 dạng toán còn lại  
- Build TUỆ Reconstruction v1.1  
- Tâm xử lý lỗi trực quan (intuition handler)

## Tuần 3 — Kiểm thử với giáo viên
- Thu 50 bài thật từ các lớp  
- So sánh chấm tay vs chấm V10  
- Ghi sai lệch và cải tiến trọng điểm

## Tuần 4 — Chuẩn bị Beta Release
- Tối ưu kết luận (CHÍNH)  
- Chuẩn hóa output UX cho giáo viên  
- Lập tài liệu hướng dẫn sử dụng  
- Xuất bản V10 Beta v1.0

---

# 4. CHỈ SỐ THÀNH CÔNG (KPI)

- Accuracy ≥ 85%  
- Vision consistency ≥ 90%  
- Feedback giống GV ≥ 75%  
- Tốc độ < 3 giây  
- Độ ổn định tương tác ≥ 95%

---

# 5. TẦM NHÌN SAU BETA

Beta chỉ là bước đệm để V10 bước vào:

- Commercial System (bản thu phí)  
- Teacher Dashboard  
- Student Error DB  
- AI Mentor per student  

V10 -> V100 trong 2025.

**Kết thúc file.**

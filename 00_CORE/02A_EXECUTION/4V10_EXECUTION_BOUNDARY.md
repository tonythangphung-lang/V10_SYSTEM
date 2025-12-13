# 4V10 EXECUTION BOUNDARY
## (Ranh giới triển khai & bảo vệ hệ thống)

Version: 1.0  
Status: LOCKED  

---

## I. MỤC TIÊU FILE

File này định nghĩa:
- khi nào được phép gọi 4V10
- khi nào tuyệt đối KHÔNG gọi
- cách bảo vệ chi phí & uy tín

---

## II. LUỒNG TRIỂN KHAI CHUẨN

INPUT (Ảnh bài làm)
↓
PHASE 1
↓
IF FLAG → 4V10
ELSE → OUTPUT


4V10 **không bao giờ** là tuyến đầu.

---

## III. CÁC FLAG HỢP LỆ ĐỂ GỌI 4V10

Phase 1 chỉ được gọi 4V10 khi có ít nhất 1 trong các flag sau:

- LOGIC_RISK
- NEAR_CORRECT
- SYMBOL_CONFLICT
- PEDAGOGY_VIOLATION
- GEOMETRY_COMPLEX
- DISPUTE_REQUEST

Không có flag → **CẤM gọi 4V10**.

---

## IV. CÁC TRƯỜNG HỢP CẤM GỌI 4V10

- bài trắc nghiệm đơn giản
- bài đại trà rõ đúng / rõ sai
- bài chỉ cần kết quả số
- gọi vì “nghi ngờ mơ hồ”
- gọi để tăng độ chính xác chung

Gọi 4V10 sai chỗ = **đốt tiền + mất chiến lược**.

---

## V. NGUYÊN TẮC TRẢ KẾT QUẢ CỦA 4V10

4V10 bắt buộc:
- giải thích được
- chỉ ra bước sai
- bám chuẩn sư phạm
- chịu trách nhiệm học thuật

4V10 **KHÔNG**:
- trả lời mơ hồ
- né tranh chấp
- nói “AI có thể sai”

---

## VI. KIỂM SOÁT CHI PHÍ

Mục tiêu:
- 4V10 xử lý ≤ 5–15% tổng bài
- chi phí trung bình toàn hệ ≤ ngưỡng cho phép

Nếu vượt:
- phải điều chỉnh flag
- không mở rộng bừa

---

## VII. ĐIỀU KHOẢN CUỐI

File này bảo vệ:
- chi phí
- uy tín
- tương lai hệ thống

Vi phạm file này = **phá hệ V10**.

---
END OF EXECUTION BOUNDARY

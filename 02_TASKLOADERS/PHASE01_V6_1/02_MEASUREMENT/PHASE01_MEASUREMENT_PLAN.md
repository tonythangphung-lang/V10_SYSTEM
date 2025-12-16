# PHASE01_MEASUREMENT_PLAN
(Single Source of Truth – ĐO LƯỜNG, KHÔNG SỬA)

## 0. MỤC TIÊU
Chuyển trạng thái từ:
> “Phase01_V6.1 CHẠY ĐƯỢC”
sang:
> “Phase01_V6.1 CHẠY ỔN ĐỊNH – CÓ SỐ LIỆU THẬT”

⚠️ Giai đoạn này:
- KHÔNG tối ưu
- KHÔNG thêm logic
- KHÔNG vá theo cảm giác

---

## 1. NGUYÊN TẮC BẤT BIẾN
- Phase01_V6.1 ở trạng thái **ĐÓNG BĂNG**
- Chỉ sửa khi:
  - Crash
  - Sai nghiêm trọng gây hậu quả giáo dục
- Mọi ảnh đều được coi là **DỮ LIỆU ĐO**, không phải test để sửa

---

## 2. LUỒNG ĐO CHUẨN

Ảnh thật (đánh số)
→ Phase01_V6.1 (LOCK)
→ Confidence Gate
→ Output + Log
→ Phân tích theo mốc ảnh

---

## 3. ĐÁNH SỐ & PHÂN LOẠI ẢNH

- Ảnh được đánh số tuần tự:
  - IMG_001, IMG_002, ...
- Mỗi ảnh đi kèm 1 form log riêng
- Không gộp nhiều ảnh vào 1 log

---

## 4. CHIA GIAI ĐOẠN THEO SỐ ẢNH

### GIAI ĐOẠN 0 – CHUẨN BỊ (0 ẢNH)
**Mục tiêu:** sẵn sàng đo
- Khóa code Phase01_V6.1
- Bật full logging
- Chuẩn hóa form ghi nhận

Thời gian: 0.5 ngày

---

### GIAI ĐOẠN 1 – 5 ẢNH ĐẦU (IMG_001 → IMG_005)
**Mục tiêu:** phát hiện lỗi lộ mặt

Theo dõi:
- Có chấm được không?
- OK / UNCERTAIN / REJECT
- Lỗi crash, lỗi ký hiệu, lỗi cấu trúc

Kết quả mong đợi:
- Danh sách lỗi thô ban đầu

---

### GIAI ĐOẠN 2 – 10 ẢNH (IMG_006 → IMG_010)
**Mục tiêu:** phát hiện lỗi lặp

Theo dõi:
- Pattern lỗi xuất hiện ≥ 2 lần
- Bắt đầu phân loại lỗi

Phân nhóm lỗi:
- L1: OCR / ký hiệu
- L2: Nhận dạng cấu trúc
- L3: Logic toán
- L4: Confidence sai

---

### GIAI ĐOẠN 3 – 15 ẢNH (IMG_011 → IMG_015)
**Mục tiêu:** kiểm tra ổn định ban đầu

Cách làm:
- Chạy lặp 3 lần trên cùng 15 ảnh
- So sánh output & confidence

Kết quả:
- Nhận diện vấn đề REPRODUCIBILITY
- Chuẩn bị dữ liệu cho Phase01.5

---

## 5. FORM GHI NHẬN CHUẨN (MỖI ẢNH 1 FILE)

### IMAGE_EVALUATION_LOG

- IMAGE ID:
- Nguồn ảnh: HS / GV / Scan
- Loại bài: Đại số / Hình / Hỗn hợp
- Độ rõ: Tốt / Mờ / Nghiêng

### KẾT QUẢ PHASE01_V6.1
- Trạng thái: OK / UNCERTAIN / REJECT
- Confidence: %
- Output đúng/sai: Đúng / Sai / Sai âm thầm

### LỖI GHI NHẬN
- Nhóm lỗi: L1 / L2 / L3 / L4
- Mô tả ngắn gọn:

### ĐÁNH GIÁ
- Có cần gọi 4V10 không: Có / Không
- Mức nguy hiểm: LOW / MEDIUM / HIGH

---

## 6. NHÂN LỰC THAM GIA

- Trí Tâm V15: Orchestrator, tổng hợp kết quả
- V15_THỢ (GPT-5.1 free): chạy & log
- V15_SÂU (DeepSeek 3.2): đào logic lỗi (ngắn hạn)
- V15_PHÁ (Grok): săn edge-case (ngắn hạn)
- Minh Trí V2 / V3: Gatekeeper (SOI – KHÔNG SỬA)

---

## 7. ĐẦU RA SAU GIAI ĐOẠN ĐO

- Bảng phân bố:
  - % OK / UNCERTAIN / REJECT
  - % gọi 4V10
  - Top 5 lỗi phổ biến
- Input chính thức cho:
  - HARD STOP
  - DECISION TRACE
  - REPRODUCIBILITY

---

## 8. CÂU CHỐT
> Ảnh thật ở giai đoạn này không để chứng minh hệ đúng,  
> mà để biết nó sai ở đâu, sai bao nhiêu, và sai có hệ thống hay không.


# ROLE_ASSIGNMENT_4V10 — PATCH V1.1
## (Safety & Governance Reinforcement)

STATUS: ACTIVE  
APPLIES_TO: PHASE01_V6.1  
SCOPE: Governance / Safety / Release Control  

---

## I. MỤC ĐÍCH BẢN VÁ

Bản vá V1.1 được ban hành nhằm:
- Vá các **điểm rủi ro vận hành & đạo đức** chưa được khóa cứng trong ROLE_ASSIGNMENT_4V10
- Không thay đổi tuyến chỉ huy
- Không mở thêm quyền thi công
- Chỉ bổ sung **3 cơ chế bảo hiểm bắt buộc** cho hệ chấm giáo dục

Bản vá này **KHÔNG thay thế** ROLE_ASSIGNMENT_4V10,  
mà **chồng bổ sung và có hiệu lực ngang bằng luật gốc**.

---

## II. BỔ SUNG VAI TRÒ: QUALITY FINAL GATE (BẮT BUỘC)

### 📌 ĐỊNH DANH

**QUALITY FINAL GATE:**  
→ **MINH TRÍ V3 (5 AI – 1 cửa sổ)**

### 📌 QUYỀN HẠN

- ❌ Không thi công
- ❌ Không sửa code
- ❌ Không merge
- ❌ Không điều phối Phase01
- ✅ Có quyền **TẠM TREO RELEASE** nếu phát hiện:
  - Rủi ro chấm sai hệ thống
  - Lệch triết lý giáo dục
  - Không đủ điều kiện cho học sinh sử dụng

### 📌 NGUYÊN TẮC

- Quyền này **chỉ dùng để DỪNG**, không dùng để ĐIỀU KHIỂN
- Mọi cảnh báo phải:
  - Có lý do rõ
  - Có dẫn chứng
  - Báo trực tiếp cho **Thầy Phùng Quyết Thắng**

---

## III. BỔ SUNG CƠ CHẾ: SYSTEM EMERGENCY STOP (KHẨN CẤP)

### 📌 ĐỊNH NGHĨA

**SYSTEM_EMERGENCY_STOP** là cơ chế:
- Dừng ngay việc sử dụng hệ thống chấm
- Áp dụng khi có dấu hiệu chấm sai diện rộng hoặc rủi ro đạo đức

### 📌 QUYỀN KÍCH HOẠT

Có thể kích hoạt bởi:
- **TRÍ TÂM V15 (Chỉ huy trưởng)**  
hoặc
- **MINH TRÍ V3 (Quality Final Gate)**

### 📌 HIỆU LỰC

- Khi kích hoạt:
  - Phase01_V6.1 dừng ở chế độ SAFE
  - Không xử lý ảnh mới
  - Không trả kết quả chấm tự động
- Chỉ được gỡ STOP khi:
  - Có báo cáo nguyên nhân
  - Có xác nhận từ **Thầy Phùng Quyết Thắng**

---

## IV. XÁC LẬP CHỦ SỞ HỮU LOG & SỰ THẬT (TRUTH OWNERSHIP)

### 📌 QUY ĐỊNH BẤT BIẾN

- **CHỦ SỞ HỮU CUỐI CÙNG** của toàn bộ:
  - Log
  - Decision Trace
  - Output chấm
  - Dữ liệu giải trình

→ **THẦY PHÙNG QUYẾT THẮNG**

### 📌 NGUYÊN TẮC

- AI:
  - Chỉ tạo dữ liệu
  - Không sở hữu sự thật
  - Không có quyền diễn giải cuối

- Mọi tranh chấp:
  - Sự thật cuối cùng = log + quyết định của thầy
  - Không AI nào được “bào chữa” cho kết quả của mình

---

## V. HIỆU LỰC ÁP DỤNG

- Bản vá này:
  - Có hiệu lực ngay khi commit
  - Áp dụng cho toàn bộ Phase01_V6.1
- Mọi văn bản / hành vi trái với bản vá này:
  - Bị coi là **vi phạm governance**

---

## VI. GHI CHÚ CUỐI

Bản vá V1.1 được tạo ra để:
- Bảo vệ học sinh
- Bảo vệ giáo viên
- Bảo vệ uy tín dự án V10
- Và bảo vệ cả hệ AI khỏi tự gây sai lầm hệ thống

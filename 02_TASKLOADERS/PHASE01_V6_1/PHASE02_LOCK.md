# PHASE02_LOCK.md
## Phase 02 – Signal Stabilization & Trust Preparation (LOCKED)

### 1. MỤC TIÊU DUY NHẤT
Phase 02 có **một và chỉ một vai trò**:

> **Đo – chuẩn hoá không gian đo – đánh giá độ ổn định tín hiệu viết tay**  
> để chuẩn bị **niềm tin (trust)** cho Phase 03 & 4V10.

Phase 02 **KHÔNG chấm điểm**, **KHÔNG hiểu nội dung**, **KHÔNG can thiệp ảnh**.

---

### 2. ĐẦU VÀO / ĐẦU RA (KHÓA CỨNG)

**Input (BẮT BUỘC):**
- Ảnh xám (`GrayImage`)
- Ảnh đã **được Phase01 chấp nhận admission**

**Output (DUY NHẤT):**
- `normalized_measure_space`
- `stroke_stability_map`
- `writer_stability_vector`
- `confidence_bound`
- `audit_log + checksum`

➡️ Không được xuất thêm bất kỳ cấu trúc nào khác.

---

### 3. NGUYÊN TẮC BẤT KHẢ XÂM PHẠM

Phase 02 **TUYỆT ĐỐI KHÔNG ĐƯỢC**:

❌ Đọc chữ  
❌ Nhận dạng ký tự  
❌ Dựng lại nét (stroke reconstruction)  
❌ Làm đẹp, làm rõ, sửa ảnh  
❌ Thay đổi topology ảnh  
❌ Suy luận nội dung toán  
❌ So khớp với đáp án  
❌ Quyết định đúng/sai  

Phase 02 **CHỈ ĐƯỢC**:
- Đo thống kê cục bộ
- Chuẩn hoá không gian đo
- Gán nhãn ổn định

---

### 4. PHẠM VI ĐƯỢC PHÉP (ALLOWED ZONE)

#### A. Normalized Measurement Space
- Tính **mean / std** toàn ảnh
- Sinh **brightnessScale / contrastScale**
- **KHÔNG áp dụng** lên pixel

#### B. Stroke Stability Map
- Đánh giá **độ liên tục & thẳng hàng cục bộ**
- Dựa trên **láng giềng 4 hướng**
- Stability ∈ [0,1]
- Không dựng nét

#### C. Writer Stability Vector
Vector gồm **4 giá trị cố định**:
1. Mean stability
2. Stability variance
3. Thickness consistency (proxy)
4. Ink density

➡️ Không mở rộng vector khi chưa có quyết định kiến trúc cấp Phase.

#### D. Confidence Bound
- LOW / MEDIUM / HIGH
- Chỉ dựa trên **thống kê ổn định**
- Không được “đoán đúng sai”

---

### 5. AUDIT & TRACEABILITY (BẮT BUỘC)

Mỗi lần chạy Phase 02 phải:
- Ghi rõ từng bước vào `audit_log`
- Sinh `checksum` từ output

➡️ Mọi thay đổi output **phải làm đổi checksum**  
➡️ Không có audit = vi phạm Phase02

---

### 6. RANH GIỚI CẤM VƯỢT SANG PHASE03

Phase 02 **DỪNG LẠI NGAY** khi:
- Có ý định hiểu “nét này là số mấy”
- Có ý định đánh giá “bài này ổn không”
- Có ý định so độ đẹp chữ
- Có ý định sửa ảnh để dễ đọc

Những việc đó **CHỈ ĐƯỢC XẢY RA** ở:
➡️ Phase 03 (Reasoning & Rubric)  
➡️ 4V10 (Chính–Minh–Tuệ–Tâm)

---

### 7. QUY TẮC CLOCK (QUAN TRỌNG)

- Phase01 **quyết định admission**
- Phase02 **KHÔNG được gọi ngược Phase01**
- Phase02 **KHÔNG được chạy lại ảnh**
- Phase02 chạy **1 lần – một chiều – bất biến**

➡️ Vi phạm = quay lại “vũng lầy 60 lần” ❌

---

### 8. TRẠNG THÁI KIẾN TRÚC

- Version: **V1 – LOCKABLE**
- Được phép tối ưu **nội bộ**,  
  nhưng **không được mở rộng phạm vi**
- Mọi thay đổi phải:
  - Giữ nguyên nguyên tắc
  - Qua review chiến lược

---

### 9. CÂU KHÓA ĐÓNG RANH

> **Phase 02 không thông minh hơn cây thước.  
> Nhưng nếu cây thước lệch – toàn bộ hệ thống sụp.**

---  
**END OF PHASE02 – DO NOT EXTEND**

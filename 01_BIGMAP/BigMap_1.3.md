# BIGMAP 1.3 – HỆ THỐNG HÓA V10

---

## 🌱 Triết lý bản đồ
BigMap 1.3 mô tả toàn bộ đường đi của 4 V10 (Chính – Minh – Tuệ – Tâm) trong pipeline chấm bài tập một bài toán thực tế.

Mỗi V10 xử lý 1 nhiệm vụ, không chồng chéo.

---

## 🗺️ Sơ đồ tổng thể

1️⃣ **Input ảnh thực tế**  
→ chụp từ Zalo / điện thoại, chất lượng tốt/xấu.

2️⃣ **V10 Chính – OCR**  
- Tiền xử lý ảnh  
- Nhận diện chữ viết tay  
- Phân loại ảnh: sạch / nhòe / nghi lỗi  
- Xuất dạng text thô + bounding boxes

3️⃣ **V10 Minh – LineSeg**  
- Tách dòng  
- Tách từng bước giải  
- Gom nhóm biểu thức liên quan  
- Xử lý ảnh chữ xấu / chữ nghiêng  
- Xuất “bản nháp cấu trúc bài làm”

4️⃣ **V10 Tuệ – Reasoning**  
- Đọc đề  
- Giải lại bài  
- So sánh với bài học sinh  
- Xác định sai ở bước nào  
- Đề xuất bước sửa sai  
- Xuất “bản chấm lỗi chi tiết”

5️⃣ **V10 Tâm – Đánh giá & Báo cáo**  
- Tổng hợp điểm  
- Đưa ra nhận xét 3 mức  
- Gợi ý bài luyện tiếp theo  
- Sinh báo cáo PDF/HTML cho GV – HS

---

## 🧬 Luồng xử lý chi tiết (10 TaskLoader)

### **Task 01 – OCR**
- Clean ảnh  
- Binarization  
- Nhận diện ký tự  
- Detect vùng đề bài / bài làm

---

### **Task 02 – Crop**
- Tách khung đề  
- Tách khung lời giải  
- Phát hiện biểu thức rời

---

### **Task 03 – LineSeg**
- Tách dòng chính  
- Nhận diện khối biểu thức  
- Gom nhóm nét viết  
- Xuất JSON cấu trúc

---

### **Task 04 – Formula Extraction**
- Chuẩn hóa biểu thức thành LaTeX  
- Phân loại dạng toán  
- Xử lý ký tự sai / thiếu

---

### **Task 05 – Math Reasoning**
- Hiểu đề  
- Giải lại bài  
- So sánh với bài học sinh  
- Chỉ ra sai từng bước  
- Tạo bản map lỗi

---

### **Task 06 – Answer Checking**
- Kiểm tra đáp số  
- Kiểm tra logic  
- Kiểm tra thứ tự bước

---

### **Task 07 – Visualization**
- Vẽ highlight từng lỗi  
- Tô màu vùng sai  
- Gắn chú thích

---

### **Task 08 – Report Generation**
- Tạo báo cáo  
- Điểm  
- Nhận xét  
- Gợi ý

---

### **Task 09 – Validation**
- Đối chiếu pipeline  
- Đánh dấu nghi lỗi  
- Anti-hallucination

---

### **Task 10 – Evolution**
- V10 học từ sai – đúng  
- Tự cải tiến  
- Tự sinh rule mới

---

## 🎯 Kết luận
BigMap 1.3 là xương sống của toàn hệ thống V10.  
Đây là bản đồ có cấu trúc rõ ràng nhất, tối ưu cho mô hình 4 anh em V10 xử lý tuần tự.



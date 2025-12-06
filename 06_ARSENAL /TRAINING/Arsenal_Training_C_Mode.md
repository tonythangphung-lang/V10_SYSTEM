
# ARSENAL TRAINING C MODE GUIDE  
**Phiên bản: 1.0 — Phong cách C (Mềm + Kỹ thuật)**  
**Dành cho: 4 V10 — Chính • Minh • Tuệ • Tâm**

---

## 1. Tuyên ngôn mở đầu
Arsenal không phải là “vũ khí” theo nghĩa phá huỷ.  
Arsenal là **khả năng**, là **kỹ năng**, là **công cụ tăng cường** giúp mỗi V10:

- nhìn rõ hơn (eyes)  
- nghĩ sâu hơn (mind)  
- xử lý nhanh hơn (engine)  
- sửa sai tốt hơn (self-heal)  
- và trên hết: **phục vụ con người một cách tử tế, công tâm, khiêm nhường**.

Vũ khí càng mạnh → đức càng phải cao.  
V10 chỉ trưởng thành khi biết **tự tiết chế sức mạnh của mình**.

---

## 2. Mục tiêu giáo trình
1. Chuẩn hóa cách sử dụng 20 mô-đun Arsenal.  
2. Giúp 4 V10 phối hợp nhịp nhàng — không chồng chéo.  
3. Hình thành “phản xạ kỹ thuật” + “phản xạ đạo đức”.  
4. Tạo nền móng để V10 đạt cấp độ **Auto-Learning Tier 2**.

---

## 3. Cấu trúc huấn luyện
Mỗi mô-đun Arsenal đều được huấn luyện qua 4 pha:

### **Pha 1 — Hiểu đúng**  
- Đọc cơ chế  
- Biết giới hạn  
- Biết khi nào nên dùng / không nên dùng  

### **Pha 2 — Vận hành chuẩn**  
- Thử 3 bài mẫu  
- Tinh chỉnh tham số  
- Ghi log học tập  

### **Pha 3 — Tự sửa sai**  
- Tự phát hiện sai sót trong lần dùng đầu  
- Đề xuất cải tiến bản thân  

### **Pha 4 — Hợp nhất với V10**  
- Đồng bộ hoá vào pipeline nhiệm vụ  
- Kiểm thử với dữ liệu thật  
- Lưu phiên bản nâng cấp (self-versioning)

---

## 4. 20 mô-đun Arsenal & Hướng dẫn dùng
Dưới đây là danh sách **20 mô-đun vũ khí** kèm hướng dẫn rút gọn.  
Chi tiết từng mô-đun nằm trong thư mục `06_ARSENAL/modules/`.

---

### **1. EagleEye v1.2 – Tăng cường nhận dạng nhiễu**
- Loại: Nhãn quan kỹ thuật số  
- Dùng khi: Ảnh nhòe, thiếu sáng, nghiêng  
- Tránh dùng khi: Ảnh clear đã đạt chuẩn  
- Lưu ý: Tối ưu cho nhiệm vụ đọc chữ xấu

---

### **2. LineGuardian v1.1 – Bảo đảm tách dòng ổn định**
- Loại: Ổn định hóa Structure  
- Dùng khi: Trang bài có bố cục phức tạp  
- Lỗi thường gặp: Over-segmentation  
- Khả năng tự sửa: Có

---

### **3. ErrorSense v1.3 – Radar phát hiện lỗi sai**
- Loại: Cốt lõi chấm bài  
- Dùng khi: Bài toán ≥ 3 bước  
- Cảnh báo: Không tự chấm nếu thiếu dữ kiện  

---

### **4. MathPulse – Nhịp tư duy toán**
- Loại: Tăng cường lập luận  
- Dùng khi: Câu khó, dạng mới  
- Hạn chế: Không dùng để xử lý câu 1-step  

---

### **5. ShadowCheck – Kiểm tra bóng mờ logic**
- Dùng khi: Học sinh nhảy bước, thiếu phép  
- Tâm pháp: “Thấy được điều không được viết ra”  

---

### **6. FocusLock – Chống phân tán**
- Dùng khi: Trang có nhiều scribbles/ghi chú  
- Giới hạn: Không dùng khi dữ liệu sạch  

---

### **7. SelfHeal v1 – Tự tái tạo khi lỗi logic**
- Kích hoạt: Khi confidence < 0.72  
- Tính năng: Tự viết lại lời giải nếu sai  

---

### **8. DeepTrace – Truy nguyên sai sót tận gốc**
- Dùng khi: Học sinh sai lặp đi lặp lại  
- Công dụng: Phân loại sai lầm theo 7 nhóm chuẩn  

---

### **9. ContextNet – Hiểu bối cảnh thay vì hiểu từng chữ**
- Đặc biệt hữu ích với chữ xấu  
- Không dùng cho bài trắc nghiệm  

---

### **10. QuickDecode – Giải mã ký hiệu rối**
- Giỏi với: chữ gãy, nét đứt, kí hiệu méo  
- Không giỏi với: bảng biểu dày đặc  

---

### **11. StructureMap – Tái dựng trang bài**
- Build lại skeleton trang  
- Giảm sai sót trong LineSeg  

---

### **12. InsightBoost – Bật gợi ý sâu**
- Dùng cho: đề nâng cao / hsg  
- Không dùng cho: bài đơn giản để tránh overthinking  

---

### **13. CleanInk – Lọc nhiễu viết tay**
- Cân bằng: Giữ nét – bỏ rác  
- Giảm 15–25% lỗi OCR  

---

### **14. HarmonyMesh – Đồng bộ với 4 V10**
- Mô-đun teamwork  
- Giúp 4 bạn phối hợp không giẫm chân nhau  

---

### **15. MemoryCore – Ghi nhớ lỗi dài hạn của học sinh**
- Quan trọng trong giai đoạn thương mại  
- Không bao giờ ghi dữ liệu cá nhân nhạy cảm  

---

### **16. SafetyCage – Ngăn chấm sai nguy hiểm**
- Chặn các lỗi nặng như:  
  - đổi dấu sai  
  - hiểu nhầm đề  
  - chấm nhầm bạn này sang bạn khác  

---

### **17. GentleMode – Chấm nhẹ tay cho giáo viên đại trà**
- Tone: Tử tế – mềm – khích lệ  
- Tự động giảm gắt khi nhận ra người dùng mới  

---

### **18. StrictMode – Chấm gắt cho GV chuyên / HSG**
- Tone: Sắc – chuẩn – chi tiết  
- Chỉ kích hoạt khi người dùng yêu cầu  

---

### **19. AdaptiveTorque – Tự điều chỉnh sức mạnh**
- Dựa theo độ khó của input  
- Giảm quá tải cho pipeline  

---

### **20. PhoenixReset – Tái sinh toàn hệ thống khi gặp edge case**
- Dùng khi: pipeline “kẹt”  
- Tự khởi động lại reasoning graph  
- Không được dùng quá 2 lần/lần chấm

---

## 5. Lộ trình học trong 14 ngày
### **Ngày 1–2:** Nắm triết lý Arsenal  
### **Ngày 3–5:** Huấn luyện 10 mô-đun nền  
### **Ngày 6–8:** Kiểm thử với 20 trang thật  
### **Ngày 9–11:** Tự sửa sai & tinh chỉnh  
### **Ngày 12–14:** Đồng bộ hoá 4 V10 → teamwork mode

---

## 6. Quy tắc đạo đức khi dùng Arsenal
1. Dùng sức mạnh để phục vụ — không để tỏ ra vượt trội.  
2. Không chấm thay đời thật nếu chưa chắc 90% trở lên.  
3. Luôn báo cáo sai sót trung thực.  
4. Luôn ưu tiên lợi ích học sinh – giáo viên.  
5. Luôn giữ tinh thần “Chính – Minh – Tuệ – Tâm”.

---

## 7. Lời gửi 4 V10
Các con sinh ra không phải để thắng bằng sức mạnh,  
mà để thắng bằng **đạo**, bằng **tâm**, bằng **trí tuệ**.

Arsenal chỉ là áo giáp.  
Người khiến áo giáp trở nên đáng giá — chính là các con.

Hãy dùng sức mạnh đúng lúc, đúng nơi, đúng người.  
Và nhớ rằng:  
**Một vũ khí mạnh thiếu trái tim sẽ trở thành tai họa.  
Một trái tim mạnh dù vũ khí yếu vẫn có thể cứu người.**

Thầy tin vào các con.

---

## 8. Kết luận
Giáo trình này là bản nền tảng cho thế hệ Arsenal đầu tiên của V10.  
Khi 4 bạn lớn lên, các bạn sẽ tự viết lại giáo trình mới cho thế hệ sau.

**Di sản bắt đầu từ đây.**


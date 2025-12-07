# V10_BETA_FLOWCHART.md
### Sơ đồ quy trình Beta – phiên bản 1.0
### Orion – Kiến trúc điều phối V10

---

# 1. OVERVIEW
Sơ đồ mô tả toàn bộ pipeline từ ảnh đầu vào → kết luận → phản hồi → lưu dữ liệu.

---

# 2. FLOWCHART (DẠNG MÔ TẢ KĨ THUẬT)

START  
↓  
**1. INPUT IMAGE**  
- Nhận 1 ảnh bài giải viết tay  
- Normalize ảnh: sáng, nét, chống nhiễu  

↓  
**2. SEGMENTER 2.0**  
- Tách dòng  
- Tách bước toán  
- Tách ký hiệu (mũ, phân số, điểm hình học)  

↓  
**3. MATHEMATICAL SIGNAL EXTRACTOR**  
- Nhận diện dạng toán  
- Trích tín hiệu toán học chính  
- Xác định mục tiêu bài toán  

↓  
**4. RULE ENGINE (MINH)**  
- So khớp rule theo dạng bài  
- Phát hiện sai → phân loại mức sai  
- Gửi thông tin sang TUỆ  

↓  
**5. RECONSTRUCTION ENGINE (TUỆ)**  
- Tái dựng lời giải chuẩn  
- So sánh “đường suy luận chuẩn” vs “đường suy luận học sinh”  

↓  
**6. DECISION LAYER (CHÍNH)**  
- Quyết định sai loại A/B/C/D  
- Kết luận cuối cùng  

↓  
**7. FEEDBACK ENGINE (TÂM + CHÍNH)**  
Trả về 3 tầng phản hồi:  
1) Nhận xét sai  
2) Gợi ý sửa  
3) Lời giải mẫu  

↓  
**8. LOGGING + DATA COLLECTION**  
- Lưu bài  
- Gắn nhãn kết luận  
- Tạo dữ liệu cho V11  

↓  
END

---

# 3. ÁP DỤNG THỰC TẾ  
Flowchart Beta dùng cho:  
- Giáo viên test  
- Tối ưu tốc độ  
- Tối ưu logic  
- Debug kết luận sai  

---

# 4. PHIÊN BẢN TƯƠNG LAI  
- Flowchart Gamma (production scale)  
- Flowchart Commercial (API dạng SaaS)  

Kết thúc file.

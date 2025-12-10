# PHASE01_TEST_KIT_V1

### (Bộ kiểm thử 7 TaskLoader — chạy 1 lần là biết đúng sai)
---

## 1. TEST CHO TASK 00
- Ảnh mờ  
- Ảnh quay 90°  
- Ảnh không phải bài Toán  
- Ảnh crop mất mép  

Expected output: `valid = false` hoặc flags bật.

---

## 2. TEST CHO TASK 01
- OCR block detection  
- Token types  
- quality_score >= 0.8  

---

## 3. TEST CHO TASK 02
- Crop đúng bounding box  
- Không lệch quá 10px  

---

## 4. TEST CHO TASK 03
- Phát hiện đúng số dòng  

---

## 5. TEST CHO TASK 04
- Parse đúng 10 biểu thức cơ bản  

---

## 6. TEST CHO TASK 05
- Reasoning đúng từng bước  

---

## 7. TEST CHO TASK 06
- Đánh giá đúng bài mẫu (10 case)  



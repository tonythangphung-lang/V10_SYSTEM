# TASKLOADER 04 — FORMULA EXTRACTION
askLoader 04 — FORMULA EXTRACTION (V10 MINH + V10 TUỆ)
## 1. Mục tiêu
- Chuyển chữ OCR thành biểu thức có cấu trúc (LaTeX)
- Nhận biết dạng toán: phương trình, bất phương trình, số học,…

## 2. Input
- JSON từ Task 03

## 3. Output
- LaTeX sạch:
  x + 5 = 12
- JSON dạng toán:
  type: "linear_equation"

## 4. Quy trình
- Parse token  
- Detect operator  
- Detect vertical alignment (phân số)  
- Fix lỗi OCR: “l” → “1”, “o” → “0”, “-” → “–”

## 5. Kiểm thử
- 10 biểu thức chuẩn  
- 10 biểu thức xấu  


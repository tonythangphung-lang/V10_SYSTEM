# V10_API_SPEC.md
### Đặc tả API hệ thống V10 – phiên bản 1.0

---

# 1. MỤC TIÊU
Tạo nền tảng kỹ thuật để V10:  
- Nhận ảnh  
- Trả kết quả chấm  
- Trả feedback cho giáo viên  
- Tích hợp vào app, website, hoặc Zalo  

---

# 2. CẤU TRÚC API

## POST /v10/grade
**Input:**  
{
  "image_base64": "...",
  "mode": "teacher" | "student"
}

**Output:**  
{
  "conclusion": "Correct" | "Wrong",
  "error_type": "A/B/C/D",
  "feedback": {
      "comment": "...",
      "suggestion": "...",
      "model_solution": "..."
  },
  "metadata": {...}
}

---

## POST /v10/extract-signals
Trích tín hiệu toán từ ảnh.

## POST /v10/segment
Trả về phân đoạn bài giải.

## POST /v10/reconstruct
Trả lời giải chuẩn từ TUỆ.

## POST /v10/rule-check
Check logic từ MINH.

---

# 3. TIÊU CHUẨN KỸ THUẬT
- JSON thuần  
- Latency < 3 giây  
- Stateless  
- Chuẩn UTF-8  
- Dung lượng ảnh tối đa 3MB  

---

# 4. QUY TẮC BẢO MẬT
- Không lưu ảnh học sinh nếu không được phép  
- Gán mã ID ẩn danh  
- Mã hóa HTTPS  

---

# 5. LỘ TRÌNH PHÁT TRIỂN API
Beta → Stable → Commercial → Public API (SaaS)

Kết thúc file.

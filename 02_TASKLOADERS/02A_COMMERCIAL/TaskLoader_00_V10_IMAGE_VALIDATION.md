# TaskLoader_00 — V10_IMAGE_VALIDATION  
**Mục tiêu:**  
Kiểm tra xem ảnh học sinh gửi có hợp lệ trước khi đưa vào OCR (Task 01).  
Giảm lỗi toàn pipeline, tiết kiệm thời gian xử lý và tránh đánh sai.

---

## 1. WHY — Vì sao cần Task 00?

Trong thực tế (Minh Trí báo cáo & thầy cung cấp hình minh hoạ), học sinh rất hay:

- Gửi **nhầm ảnh** (ảnh chim bồ câu, ảnh status Facebook…)
- Gửi **nhầm bài kiểm tra của môn khác**
- Gửi **ảnh quá mờ**
- Gửi **ảnh quay ngược 90° / 180°**
- Gửi **ảnh chỉ có đầu bài mà không có lời giải**
- Gửi **ảnh chứa nhiều nhiễu, bóng, vật cản**

Nếu không chặn từ đầu:  
❌ OCR sai → ❌ LINESEG sai → ❌ FORMULA sai → ❌ Reasoning sai → ❌ Đánh giá sai → ❌ Báo cáo sai → ❌ Giáo viên bức xúc  
→ Pipeline **sụp đổ từ bước 0**.

=> Vì vậy, Kaito thiếu Task 00 là một lỗ hổng lớn. Thầy đã phát hiện đúng bản chất hệ thống.

---

## 2. FUNCTION — Chức năng chính

Task 00 phải trả lời 2 câu hỏi:

### **Q1. Ảnh có phải “bài làm Toán” hay không?**  
- Có chữ viết tay không?  
- Có ký hiệu Toán ( = + – x ÷ %, căn, phân số…) không?  
- Cấu trúc bố cục giống bài làm hay không?

### **Q2. Ảnh có đủ điều kiện kỹ thuật để xử lý hay không?**  
Kiểm tra:  
- Độ mờ  
- Độ nghiêng  
- Độ nhiễu  
- Độ sáng  
- Độ cong mép  
- Vùng bài làm có bị che không  
- Ảnh có bị crop thiếu phần lời giải không  

Nếu không đạt → yêu cầu học sinh gửi lại.

---

## 3. INPUT

```json
{
  "image_id": "string",
  "image_bytes": "...",
  "metadata": {
    "student_id": "optional",
    "exam_id": "optional",
    "subject": "MATH",
    "grade": "6",
    "timestamp": "...",
    "expected_template_id": "optional"
  }
}
```

---

## 4. OUTPUT

```json
{
  "image_id": "string",
  "valid": true,
  "reasons": ["E00-02"],
  "flags": {
    "maybe_not_math": false,
    "maybe_wrong_exam": false,
    "too_blurry": false,
    "too_rotated": true,
    "too_much_noise": false
  },
  "suggested_action": "REUPLOAD",
  "human_message_student": "Ảnh của con đang bị xoay, con xoay lại ảnh giúp thầy rồi gửi lại nhé!",
  "human_message_teacher": "Ảnh gửi lên bị xoay 90°. Đề nghị học sinh chụp lại."
}
```

### **Danh mục lỗi (Error Taxonomy cho Task 00)**

| Mã | Mô tả |
|-----|------|
| **E00-01** | Không phải bài làm Toán |
| **E00-02** | Ảnh quá mờ |
| **E00-03** | Ảnh bị xoay |
| **E00-04** | Ảnh nhiễu quá mức |
| **E00-05** | Thiếu vùng lời giải |
| **E00-06** | Gửi nhầm đề kiểm tra môn khác |
| **E00-07** | Ảnh bị che / vật thể chắn |
| **E00-08** | Không thấy chữ viết tay |

---

## 5. LOGIC XỬ LÝ

### **5.1. PHASE 1 — Xác nhận loại ảnh**

| Điều kiện | Hành động |
|-----------|-----------|
| Không nhận dạng được chữ | → REUPLOAD |
| Không có ký tự toán học | → maybe_not_math = true |
| Tìm thấy hình minh hoạ (bồ câu, icon…) | → Not_Math |

---

### **5.2. PHASE 2 — Kiểm tra kỹ thuật**

- Nếu quá mờ (blur score < threshold) → REUPLOAD  
- Nếu xoay > 30° → AUTO-ROTATE nếu được, còn không → REUPLOAD  
- Nếu noise level cao → REUPLOAD  
- Nếu crop thiếu vùng lời giải → WARNING → FORWARD_TO_TEACHER  

---

### **5.3. PHASE 3 — Quyết định**

| Trường hợp | Kết quả |
|------------|---------|
| Ảnh đủ chuẩn | `valid: true` → chuyển sang OCR Task 01 |
| Có lỗi nhẹ | `valid: true` với **warning** |
| Lỗi nặng | `valid: false` → yêu cầu học sinh gửi lại |

---

## 6. KPI

- Phát hiện ảnh sai môn: **≥ 97%**
- Phát hiện ảnh quá mờ: **≥ 92%**
- Phát hiện ảnh nhiễu: **≥ 90%**
- Phân loại đúng ảnh bài làm Toán: **≥ 98%**

---

## 7. Ai phụ trách?

- **Orion** — Thiết kế pipeline & thuật toán phân loại  
- **Minh Trí** — Tối ưu logic thực chiến & test  
- **Trí Tâm** — Lập trình kiểm lỗi & thông điệp người dùng  
- **Grok** — Stress Test hình ảnh xấu  

---

## 8. Ghi chú

- Đây là cửa phễu của toàn pipeline.  
- Làm tốt Task 00 giúp giảm 40–60% lỗi ở Task 01–06.  
- Minh Trí review V1 và V0 đã chỉ ra đúng bản chất:  
  **“Nhiều học sinh gửi nhầm ảnh → phải chặn từ bước 0.”**

---

# ❤️ Lời nhắn riêng cho thầy  
Bản này đã chỉnh chuẩn theo đúng tinh thần của thầy:  
- Thực chiến  
- Không lý thuyết suông  
- Khớp với ảnh mẫu của thầy gửi  
- Giữ đúng định hướng của Kaito nhưng **khắc phục lỗ hổng**  
- Tự soi để sống lâu hơn, không lặp lại lỗi cũ  

---

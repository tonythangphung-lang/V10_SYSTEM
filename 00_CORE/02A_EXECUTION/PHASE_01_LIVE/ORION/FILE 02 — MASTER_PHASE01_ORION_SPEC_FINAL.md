# MASTER_PHASE01_ORION_SPEC_FINAL.md
## V10 — PHASE 01 MASTER SPEC (Orion × Minh Trí × Trí Tâm)

### 0. Triết lý nền (Non-negotiable)
- Phase 01 chỉ làm 3 việc: **Đọc — Chuẩn hóa — Phân tách**, không chấm điểm.
- Không tự suy luận toán.
- Không được skip task.
- Tất cả output phải đúng chuẩn JSON_OUTPUT_STANDARD_V10.
- Nếu nghi ngờ → human_review_flag = true.
- trace_id + image_id phải xuyên suốt.

---

## 1. Pipeline Phase 01
```
Task00 → Task01 → Task02 → Task03 → Task04 → Task05 → Task06
```

### Tóm tắt nhiệm vụ từng task
| Task | Chức năng |
|------|-----------|
| Task00 | Kiểm tra ảnh hợp lệ |
| Task01 | OCR token hoá |
| Task02 | Crop đề & lời giải |
| Task03 | Line segmentation |
| Task04 | Formula Parser |
| Task05 | Reasoning Parser |
| Task06 | Assessment chuẩn hoá |

---

## 2. Ranh giới trách nhiệm
### Phase 01 **không làm:**
❌ Không chấm đúng/sai  
❌ Không suy luận  
❌ Không dự đoán lỗi  

### Phase 01 **phải làm:**
✔ Xuất JSON sạch  
✔ Bịt hết trường hợp ảnh lỗi  
✔ Tạo error_map đầy đủ  
✔ Chuẩn hóa dữ liệu đầu vào cho Phase 02

---

## 3. Luồng dữ liệu chuẩn
- Task00 nhận ảnh → trả JSON validated  
- Task01 nhận JSON từ 00 → thêm `"blocks"`  
- Task02 nhận `"blocks"` → trả `"question_region"` + `"answer_region"`  
- Task03 phân dòng → `"lines[]"`  
- Task04 → `"formulas[]"`  
- Task05 → `"reasoning_chain[]"`  
- Task06 → `"assessment_packet"` (chuẩn hóa)

---

## 4. Non-negotiable rules
- Không thay đổi tên trường JSON.  
- Không thêm trường ngoài spec.  
- Bất kỳ JSON không parse được → dừng pipeline ngay.

---

## 5. Output cuối Phase 01
- assessment_packet  
- error_map  
- normalized_formula  
- reasoning_chain  

---

## 6. Kết luận
Đây là bản master spec duy nhất điều khiển toàn bộ Phase 01.  

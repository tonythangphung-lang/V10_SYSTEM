# TaskLoader_00_V10_IMAGE_VALIDATION
**Version:** 3.0  
**Category:** Pre-Processing  
**Phase:** 01 – LIVE  
**Status:** READY FOR MINH TRÍ REVIEW V4

---

## 1. Purpose
Định danh và loại bỏ toàn bộ ảnh KHÔNG đủ điều kiện xử lý, để bảo vệ pipeline từ Task 01–06.  
Đảm bảo chỉ ảnh hợp lệ mới được chuyển tiếp vào OCR, Crop và LineSeg.

---

## 2. Scope
**Bao gồm:**
- Xác minh ảnh đúng môn Toán
- Xác minh ảnh có bài làm thật (không phải đề trống)
- Xác minh có chữ viết tay
- Xác minh độ rõ nét đủ để xử lý
- Xác minh đủ trang (nếu bài nhiều phần)
- Gắn cờ lỗi theo hệ E00-XX để xử lý thống nhất

**Không bao gồm:**
- Giải bài toán
- Chấm điểm
- Phân tích sai của học sinh

---

## 3. Input

```json
{
  "image_id": "IMG_001",
  "image_bytes": "...",
  "metadata": {
    "student_id": "S001",
    "grade": "6",
    "source": "zalo_upload"
  }
}

```
---

## 4. Output

```json
{
  "valid": false,
  "reasons": [
    "E00-02"
  ],
  "flags": {
    "too_blurry": true,
    "no_handwriting": false,
    "wrong_subject": false,
    "missing_solution": false,
    "flash_glare": false
  },
  "confidence_score": 0.72
}
```


---

## 5. Error Catalog (E00)

| Mã lỗi | Mô tả | Kích hoạt khi |
|-------|-------|----------------|
| **E00-01** | Sai môn học | Ảnh là Vật lý, Hóa, Sinh, Văn… |
| **E00-02** | Ảnh quá mờ | Không đọc được chữ sau blur_estimation |
| **E00-03** | Ảnh quá tối | histogram < ngưỡng |
| **E00-04** | Ảnh quá sáng | histogram > ngưỡng |
| **E00-05** | Không có chữ viết tay | handwriting_score < threshold |
| **E00-06** | Chỉ có đề – không có lời giải | text_area < min_required |
| **E00-07** | Ảnh bị cắt mất phần | edge_cut_score > threshold |
| **E00-08** | Sai định dạng ảnh | không phải PNG/JPG |
| **E00-09** | **Bị flash lóa** | vùng sáng clip > 25% ảnh |
| **E00-10** | **Thiếu trang / thiếu phần bài làm** | phát hiện mismatch giữa đề–lời giải |

---

## 6. Logic xử lý

- B1: Load ảnh và chạy module BLUR_DETECT  
- B2: Chạy SUBJECT_CLASSIFIER để xác minh môn  
- B3: Chạy HANDWRITING_DETECT để kiểm tra có chữ viết tay  
- B4: Chạy LAYOUT_ANALYZER để nhận biết:  
  - đề  
  - lời giải  
  - mức độ đầy đủ  
- B5: Rule-based trigger lỗi E00-XX  
- B6: Tổng hợp tất cả flags  
- B7: Tính `confidence_score`  
- B8: Kết luận `valid = true/false`  

---

## 7. Workflow

1. Nhận ảnh từ API Gateway  
2. Chạy bộ tiền xử lý: resize → normalize  
3. Chạy 4 module:  
   - BlurDetect  
   - SubjectClassifier  
   - HandwritingDetect  
   - LayoutAnalyzer  
4. Gắn cờ lỗi E00-XX  
5. Tính confidence_score  
6. Xuất output JSON  
7. Nếu `valid = false` → gửi human_message_teacher  

---

## 8. KPI

- Ức chế pipeline sai giảm ≥ **95%**  
- Phát hiện ảnh sai môn ≥ **98%**  
- Phát hiện ảnh quá mờ ≥ **90%**  
- Runtime ≤ **0.4s** / ảnh  

---

## 9. Responsible

- **Orion** – Kiến trúc & chuẩn hoá  
- **Minh Trí** – QA & kiểm thử edge-case  
- **Trí Tâm** – Code implementation backend  

---

## 10. Notes

- Task 00 là "tường thành đầu tiên" của toàn hệ thống.  
- Không vượt qua Task 00 → không chạy Task 01–06.  
- Nhằm giảm tải cho OCR/Crop/LineSeg và tăng tuổi thọ hệ thống.  


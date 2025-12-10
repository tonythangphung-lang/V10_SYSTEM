# PHASE01_EDGE_CASE_LIBRARY_V1.md
## V10 Phase 01 — Edge Case Library (30 trường hợp thực chiến)

### Mục tiêu
- Bịt toàn bộ lỗi ảnh thực tế học sinh gửi.
- Đảm bảo pipeline không “ngây thơ”.
- Tạo chuẩn kiểm thử bắt buộc trước triển khai.

---

# 1. Cấu trúc mỗi edge-case
```json
{
  "edge_id": "EC_001",
  "description": "Ảnh mờ (blur_score < 0.32)",
  "severity": "high",
  "task_expected_fail": "Task00",
  "expected_error_code": "E00-03",
  "mitigation": "Yêu cầu HS chụp lại"
}
```

---

# 2. Danh sách 30 edge-case bắt buộc

## Nhóm A — Ảnh lỗi đầu vào (Task00)
1. **EC_001** – Ảnh mờ nặng (blur_score < 0.32)  
2. **EC_002** – Ảnh rung tay lệch nét  
3. **EC_003** – Ánh sáng vàng + bóng đổ  
4. **EC_004** – Ảnh chụp quá tối  
5. **EC_005** – Ảnh lóa do ánh đèn  
6. **EC_006** – Ảnh nghiêng > 25°  
7. **EC_007** – Ảnh xoay 180°  
8. **EC_008** – Không phải môn Toán (text-check fail)  

---

## Nhóm B — Lỗi OCR (Task01)
9.  **EC_009** – Nét chì quá nhạt  
10. **EC_010** – Chữ dính nét  
11. **EC_011** – Phép toán viết đè lên nhau  
12. **EC_012** – Gạch xóa nhiều làm OCR nhầm  
13. **EC_013** – Kí hiệu “–” bị đọc thành “—”  

---

## Nhóm C — Crop lỗi (Task02)
14. **EC_014** – Crop mất ½ đề  
15. **EC_015** – Crop thiếu phần lời giải cuối  
16. **EC_016** – Crop nhầm mép vở làm tăng noise  
17. **EC_017** – Vùng đề/lời giải bị dính nhau  

---

## Nhóm D — Line segmentation lỗi (Task03)
18. **EC_018** – Lời giải viết sát nhau  
19. **EC_019** – Lời giải xuống dòng nhưng không có khoảng cách  
20. **EC_020** – Nhiều dòng bị OCR nhập thành 1 dòng  

---

## Nhóm E — Công thức lỗi (Task04)
21. **EC_021** – Công thức không có dấu bằng  
22. **EC_022** – Công thức chứa kí hiệu lạ  
23. **EC_023** – Học sinh viết tắt ký hiệu toán  

---

## Nhóm F — Lý luận lỗi (Task05)
24. **EC_024** – Bỏ mất bước quan trọng  
25. **EC_025** – Viết lời giải nhưng không có công thức  
26. **EC_026** – Viết sai thứ tự bước  

---

## Nhóm G — Assessment lỗi (Task06)
27. **EC_027** – Đầu vào hợp lệ nhưng reasoning rời rạc  
28. **EC_028** – Không nhận diện được dạng toán  
29. **EC_029** – Lời giải quá dài và lặp  
30. **EC_030** – Học sinh ghi nhiều nội dung không liên quan  

---

# 3. Kết luận
30 edge-case này là **bắt buộc có trong test-kit**, mọi sửa đổi phải thông qua Orion kiểm duyệt.

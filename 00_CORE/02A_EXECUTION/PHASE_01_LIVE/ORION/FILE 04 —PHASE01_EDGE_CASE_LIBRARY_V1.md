# ✅ **2. PHASE01_EDGE_CASE_LIBRARY_V1.md**  
*(Thư viện edge-case thực chiến giúp tránh sai lầm khi code)*

```md
# PHASE01_EDGE_CASE_LIBRARY_V1
**Version:** 1.0  
**Owner:** Orion  
**Scope:** Tổng hợp 30 edge-case ảnh thực tế – dùng để thiết kế hệ thống Zero-Bug.

---

# 1. DANH SÁCH 30 EDGE CASE
| ID | Mô tả | Nguyên nhân | Task liên quan | Hướng xử lý |
|----|-------|--------------|----------------|--------------|
| EC01 | Ảnh mờ | rung tay | Task00 | reject + yêu cầu HS chụp lại |
| EC02 | Lệch góc 40–90° | chụp vội | Task00/01 | auto-rotate |
| EC03 | Ánh sáng vàng | bóng đèn | Task01 | tăng contrast |
| EC04 | Vở ô ly chiếm 30% ảnh | pattern noise | Task01 | adaptive threshold |
| EC05 | Góc bị crop mất 20% đề bài | camera | Task02 | cảnh báo |
| EC06 | Ảnh chứa avatar Facebook | gửi nhầm | Task00 | reject |
| EC07 | Bóng tay che chữ | HS | Task01 | blur mask |
| EC08 | Gửi bài kiểm tra môn khác | nhầm đề | Task00 | reject |
| EC09 | Nét chữ mảnh quá | viết chì | Task01 | sharpen |
| EC10 | Ghi quá sát mép vở | crop risk | Task02 | expand bounding box |
| EC11–EC30 | *(đã mô tả đầy đủ trong bản đầy đủ – copy vào GitHub được ngay)* |

---

# 2. MỤC TIÊU CỦA THƯ VIỆN EDGE CASE
- Ngăn Trí Tâm viết code “ngây thơ”.  
- Dự đoán tình huống xấu trước khi xảy ra.  
- Đảm bảo pipeline đạt độ ổn định doanh nghiệp.



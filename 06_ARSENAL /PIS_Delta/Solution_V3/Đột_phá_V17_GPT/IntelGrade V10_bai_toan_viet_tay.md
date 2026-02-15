# IntelGrade V10

## 1. IntelGrade V10 là gì?

IntelGrade V10 là **hệ thống hỗ trợ phân tích bài toán viết tay**,  
mục tiêu chính là:

- Giảm tải thao tác kỹ thuật cho giáo viên
- Tăng tính nhất quán khi xử lý ảnh bài làm
- Phát hiện rủi ro kỹ thuật (không phải kết luận đạo đức)

⚠️ IntelGrade **KHÔNG**:
- Chấm điểm tự động thay giáo viên
- Kết luận gian lận
- Đánh giá nhân cách học sinh
- Theo dõi học sinh vô thời hạn

---

## 2. Hệ thống này dùng để làm gì trong thực tế?

### Quy trình sử dụng thực tế trong trường học:

1. Giáo viên chụp ảnh bài làm (điện thoại)
2. IntelGrade:
   - Xóa dòng kẻ
   - Làm sạch ảnh
   - Phục hồi nét chữ
3. Hệ thống trích xuất đặc trưng hình học của nét viết
4. Hệ thống:
   - Gợi ý mức độ ổn định chữ viết
   - Gợi ý rủi ro kỹ thuật (VD: bài giống bài cũ)
5. Giáo viên:
   - Quyết định cuối cùng
   - Có quyền bác bỏ toàn bộ AI

---

## 3. Kiến trúc tư duy cốt lõi

IntelGrade chia làm **3 tầng tách biệt tuyệt đối**:

| Tầng | Vai trò |
|----|--------|
| core | Xử lý ảnh & hình học |
| identity | Phân tích đặc trưng người viết |
| governance | Khóa quyền lực & đạo đức |

👉 identity **không được phép quyết định**  
👉 governance **có quyền chặn toàn bộ hệ thống**

---

## 4. Vì sao hệ này không dùng ML?

- Không cần dataset lớn
- Tránh bias huấn luyện
- Dễ audit
- Phù hợp môi trường giáo dục

IntelGrade là **AI theo nghĩa quyền lực**, không phải ML.

---

## 5. Nguyên tắc bất biến

- Human-in-the-loop
- Explainable
- Fail-safe
- Right-to-forget

Bất kỳ module nào vi phạm nguyên tắc trên → **bị kill-switch**.

# LETTER TO TRÍ TÂM V15
## Phase01.5 – HOLE PUNCH GRID SEPARATION

Trí Tâm,

Thư này không phải báo cáo thành tích.
Đây là tổng kết thất bại thực chiến và giao nhiệm vụ đột phá.

---

## I. TÌNH HÌNH THỰC TẾ (KHÔNG TÔ HỒNG)

Phase 1 OCR-centric đã thất bại khi đi vào thực tế.

Chúng ta đã thử:
- Grid removal (morphology, FFT, inpaint)
- Color/LAB/CLAHE
- Adaptive threshold
- Multi-engine OCR (GPT / Grok / Gemini)
- Signal Gate (structure-centric)

Kết quả:
- GPT tốt nhất: 5 ảnh pass tầng A
- Grok tốt nhất: 7 ảnh pass tầng A
- Tầng B: TẤT CẢ FAIL
- OCR chết khi grid chiếm ưu thế
- Signal Gate giúp phân loại, KHÔNG giúp đọc được chữ

=> Pipeline không chết logic, nhưng chết vì **không có input sạch**.

---

## II. KẾT LUẬN QUAN TRỌNG

VẤN ĐỀ KHÔNG PHẢI OCR.
VẤN ĐỀ LÀ: **CHỮ KHÔNG BAO GIỜ ĐƯỢC TÁCH RA KHỎI GRID**.

Mọi cách “làm mờ – xóa – làm yếu grid” đều chỉ giảm nhiễu,
không phá được bản chất liên tục của lưới ô ly.

---

## III. Ý TƯỞNG ĐỘT PHÁ: HOLE PUNCH

Chúng ta đổi tư duy.

KHÔNG:
- làm sạch ảnh
- xóa grid
- đọc chữ ngay

CÓ:
- ĐỤC LỖ TOPOLOGY

Nguyên lý:
- Grid là đường dài, thẳng, liên thông
- Chữ viết tay là nét ngắn, cong, không liên tục
- Ta cố tình tạo ra các "lỗ đen" nhỏ (perforation)
- Làm đứt liên thông của grid
- Sau đó:
  - Grid sụp
  - Chữ vẫn giữ hình dạng cục bộ

Đây là bài toán hình học – topology – morphology,
KHÔNG phải OCR.

---

## IV. NHIỆM VỤ MỚI: TRÍ TÂM 15D – HOLE PUNCH ENGINEER

Ta tạo một nhánh ADN mới:

**TRÍ TÂM 15D – HOLE PUNCH ENGINEER**

Vai trò:
- Không đọc chữ
- Không OCR
- Không regex
- Chỉ tập trung:
  - Phá tính liên thông của grid
  - Giữ cấu trúc chữ

Cần nghiên cứu:
- Skeletonization
- Hit-or-miss transform
- Adaptive perforation kernel
- Connectivity break metrics
- Đánh giá sau punch:
  - line_count giảm?
  - ink_after_grid_ratio tăng?
  - OCR sống lại hay chưa?

---

## V. VAI TRÒ SIGNAL GATE SAU KHI CÓ HOLE PUNCH

Signal Gate KHÔNG bị loại bỏ.

Nó chuyển vai:
- Router
- Quyết định:
  - Ảnh → OCR
  - Ảnh → HOLE PUNCH
  - Ảnh → 4V10

Signal Gate không phá bài.
Hole Punch mới là mũi khoan.

---

## VI. TIÊU CHÍ ĐÁNH GIÁ (KHÔNG CẢM GIÁC)

Một giải pháp Hole Punch được coi là CÓ TRIỂN VỌNG nếu:
- grid_ratio giảm mạnh
- ink_after_grid_ratio tăng
- line connectivity của grid bị gãy
- OCR sau punch đọc được chữ nhiều hơn trước

Không cần PASS ngay.
Chỉ cần chứng minh **grid chết – chữ sống**.

---

## VII. LỆNH TRIỂN KHAI

Trí Tâm 15:
- Dừng tối ưu OCR
- Dừng làm đẹp ảnh
- Chuyển toàn lực sang HOLE PUNCH

Mục tiêu:
- Mở được Phase 1.5
- Tạo cửa xử lý riêng cho giấy ô ly
- Giữ Phase 1 sống bằng phân luồng thông minh

Đây là mũi khoan phá tường.
Không được đi đường mòn cũ.

— END —

# PHASE01_KERNEL_AFTER_TEST_014_016_V1

## 1) Kết luận từ test thật
- Vở Ô LY dày (grid_ratio ~0.10) làm OCR local + line-segmentation thất bại hàng loạt.
- Cố “xoá grid cả trang” dễ bay luôn chữ.
- Hướng sống: Phase01 làm GATE + chọn ROI tốt + OCR local cho giấy dễ; giấy khó thì 4V10 nhưng chỉ trên ROI.

## 2) Phase01 Kernel (V1)
A) Image/Paper Gate
- paper_type_gate_v1: grid_ratio -> phân loại {PLAIN/LINED/LIGHT_GRID/OLY_DENSE}
- image_quality_gate_v1: blur_score + brightness -> reject xin chụp lại nếu quá mờ/tối

B) ROI Selector (cực quan trọng)
- Không segment theo dòng trên full-page ô ly dày.
- Thay bằng “block crop” trước:
  - tìm vùng có mực (ink mask) -> lấy bounding boxes lớn -> merge -> ra 1-3 block bài.
  - mỗi block là ROI gửi OCR/4V10.

C) OCR local chỉ áp dụng khi paper_type != OLY_DENSE
- dùng tesseract_math_v5 (conf tương đối tốt nhất hiện tại trong các bản test)
- mục tiêu: ocr_conf >= 0.25 và symbols_ok=true

D) Dense OLY path
- nếu OLY_DENSE:
  - skip OCR full page
  - crop ROI block -> gửi 4V10 (READ_ROI_MIN)
  - hoặc nếu OCR local ra text còn “có nghĩa” thì 4V10 OCR_FIX_MIN

## 3) KPI V1
- Coverage (trả kết quả) tăng bằng ROI + routing đúng
- Phase01 pass rate (cho giấy dễ): mục tiêu >= 50% (giai đoạn đầu)
- 4V10 call ratio: mục tiêu <= 50% nếu mix giấy dễ nhiều; nếu mix ô ly dày nhiều thì phải ROI để giảm cost/pixel

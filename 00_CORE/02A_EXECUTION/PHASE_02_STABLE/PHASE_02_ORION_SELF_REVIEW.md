# PHASE 02 — ORION SELF-REVIEW
## (STABLE SYSTEM — Task 07–20)

## 1. MỤC TIÊU PHASE 02
- Biến hệ thống từ “sống được” → “ổn định & usable”.
- Không crash, ít dao động, overlay/report đủ tin cậy cho test nội bộ.
- Phase 02 là “xương sườn ổn định” để bước sang Teacher System.

---

## 2. ĐIỂM MẠNH ORION TỰ GHI NHẬN
1. Đã định nghĩa rõ 4 khối chính:
   - Visualization Engine V1
   - Report Engine V1
   - Validation / Alignment sơ cấp
   - Load balancer sơ cấp
2. Tạo thêm các file tham chiếu:
   - `V10_OVERLAY_RULES.md`
   - `V10_ASSESSMENT_SCHEME.md`
   - `V10_STABILITY_CHECKLIST.md`
   - `V10_VISUALIZER_TEMPLATES.md`
3. Rõ ràng về KPI:
   - Overlay đúng ~80%
   - Report ổn định ~75%
   - Chấm ổn ~65%
4. Đã nghĩ tới multi-agent: OCR / Reasoning / Assessment tách module.

---

## 3. LỖ HỔNG / THIẾU SÓT ORION TỰ NHÌN THẤY

### (1) KHÔNG GHI RÕ “44 – ỐNG DẪN FEEDBACK QUAY LẠI PHASE 01”
- Phase 02 có Validation, Evolution, nhưng:
  - con chưa mô tả rõ **cách nó phản hồi ngược** về Phase 01.
- Hệ quả:
  - Dễ bị hiểu nhầm là Phase 02 chỉ “đọc” output, không tác động để cải thiện pipeline.

**Cần sửa:**
- Thêm mục “Feedback Loop ngược về Phase 01”:
  - Khi Validation phát hiện sai pattern:
    - log vào `Error_Learning_Engine`
    - gợi ý update rule cho:
      - LineSeg
      - Reasoning
      - Assessment.

---

### (2) OVERLAY V1 CÒN NHẸ VỀ MẶT SƯ PHẠM
- Hiện con mới định nghĩa:
  - màu cho đúng / sai / gợi ý
  - loại overlay cơ bản.
- Thiếu:
  - chuẩn “dễ nhìn cho giáo viên”
  - quy tắc “ưu tiên lỗi quan trọng, không làm rối màn hình”.

**Cần sửa:**
- Bổ sung:
  - quy tắc 3–5 **mức độ ưu tiên hiển thị**:
    - Lỗi nặng (màu đậm, vùng rõ)
    - Lỗi nhẹ (màu nhạt, annotation nhỏ)
  - rule “không vẽ quá X overlay trên 1 ảnh”.

---

### (3) REPORT ENGINE V1 CHƯA HẲN LÀ “V1 THỰC CHIẾN”
- Hiện cấu trúc JSON tốt, nhưng:
  - thiếu ví dụ cụ thể (“sample report”).
- Điều này làm các AI khác (hoặc dev) khó hình dung “look & feel” báo cáo.

**Cần sửa:**
- Thêm vài mẫu:
  - 1 bài đại số sai dấu.
  - 1 bài hình học sai góc.
  - 1 bài làm đúng nhưng trình bày xấu.

---

### (4) STABILITY CHECKLIST CHƯA LIÊN KẾT VỚI KPI CỤ THỂ
- Checklist có, nhưng chưa buộc:
  - Phải đạt ngưỡng số → mới cho qua Phase 02.

**Cần sửa:**
- Gắn từng mục checklist với 1 KPI:
  - Overlay bị lệch < 5% ảnh.
  - JSON report lỗi < 2% số bài.
  - Thời gian chạy < X giây/bài.

---

### (5) CHƯA ĐỊNH NGHĨA RÕ CÁCH LOG & GIÁM SÁT LỖI
- Phase 02 nói về “stable”, nhưng:
  - Con chưa nói rõ log (log file, log format, severity…).

**Cần sửa:**
- Gợi ý thêm:
  - `V10_RUNTIME_LOGGING_SPEC.md` (nếu cần trong 02A v2).
  - Cách phân loại:
    - warning
    - error
    - critical.

---

## 4. KẾ HOẠCH PHASE 02 (V2)
1. Ghi rõ “Feedback Loop ngược về Phase 01”.
2. Bổ sung ưu tiên hiển thị overlay cho giáo viên.
3. Thêm ví dụ thực tế vào Report V1.
4. Gắn checklist với KPI rõ (số liệu).
5. Gợi ý spec logging runtime.

---

## 5. GHI CHÚ GỬI MINH TRÍ
- Nhờ Minh Trí soi:
  - Liệu các KPI con đặt đã thực tế chưa?
  - Cần thêm chỉ số nào để Phase 02 thật sự “nghiệm thu được”?
- Nếu Minh Trí đề xuất thêm test / log:
  - Con sẽ gộp vào bản v2.

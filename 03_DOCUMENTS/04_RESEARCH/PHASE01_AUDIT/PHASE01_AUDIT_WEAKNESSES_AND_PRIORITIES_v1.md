# PHASE01 AUDIT — WEAKNESSES & PRIORITIES

STATUS: LOCKED_FOR_REFERENCE  
OWNER: Thầy Thắng  
USAGE: Audit / Risk Review / Decision Reference  

---

## I. MỤC ĐÍCH BÁO CÁO

Báo cáo này dùng để:
- Ghi nhận các **điểm yếu kỹ thuật – hệ thống** của Phase01_V6_1
- Xác định **thứ tự ưu tiên bắt buộc phải xử lý**
- Làm căn cứ **ra quyết định cho phép hoặc không cho phép triển khai với học sinh**

Báo cáo **không nhằm phê phán cá nhân**, mà nhằm:
- Bảo vệ chất lượng giáo dục
- Bảo vệ uy tín người dạy
- Bảo vệ hệ thống V10 về dài hạn

---

## II. KẾT LUẬN TỔNG QUÁT

- Phase01_V6_1 **đã chạy được end-to-end**
- Tuy nhiên: **CHƯA ĐẠT để sử dụng cho 200 học sinh**
- Nguyên nhân chính: **thiếu các van an toàn bắt buộc của hệ chấm giáo dục**

=> Cần **bịt lỗ hổng đúng thứ tự**, không mở rộng phạm vi.

---

## III. ĐIỂM YẾU NGHIÊM TRỌNG & ƯU TIÊN XỬ LÝ

---

### 🔴 1. HARD STOP — NGƯỠNG DỪNG CỨNG (ƯU TIÊN SỐ 1)

**Hiện trạng**
- Hệ thống có xu hướng cố gắng chấm trong mọi trường hợp
- Không có cơ chế từ chối chấm khi độ chắc chắn không đủ

**Rủi ro**
- Chấm sai nhưng không biết sai
- Tổn hại trực tiếp đến uy tín giáo dục

**Yêu cầu bắt buộc**
- Phải có trạng thái: judgement_state = ACCEPT | UNCERTAIN | REJECT

- Khi REJECT:
- Không trả đáp án
- Yêu cầu giáo viên xem lại
- Ghi log lý do từ chối

**Mức độ ưu tiên**
- 🔴🔴🔴 — BẮT BUỘC xử lý trước mọi việc khác

---

### 🔴 2. DECISION TRACE — LOG GIẢI TRÌNH (ƯU TIÊN SỐ 2)

**Hiện trạng**
- Có log kỹ thuật
- Không đủ để trả lời câu hỏi: “Vì sao hệ thống kết luận như vậy?”

**Rủi ro**
- Không giải trình được với giáo viên / phụ huynh
- Không truy vết được nguyên nhân khi xảy ra lỗi

**Yêu cầu bắt buộc**
- Mỗi bài chấm phải có:
- decision_id
- các bước suy luận chính
- confidence theo từng bước
- lý do ACCEPT / REJECT / UNCERTAIN
- kết luận cuối cùng

**Mức độ ưu tiên**
- 🔴🔴🔴 — Chỉ đứng sau HARD STOP

---

### 🔴 3. REPRODUCIBILITY — CHẠY LẶP ỔN ĐỊNH (ƯU TIÊN SỐ 3)

**Hiện trạng**
- Chưa có bằng chứng chạy lặp ổn định
- Chưa test có kiểm soát trên cùng tập dữ liệu

**Rủi ro**
- Kết quả không nhất quán theo thời gian
- Không thể xác định lỗi hệ thống hay lỗi dữ liệu

**Yêu cầu bắt buộc**
- Một tập ảnh cố định
- Chạy lặp ≥ 10 lần
- Kết quả không thay đổi bản chất

**Mức độ ưu tiên**
- 🔴🔴 — Sau khi hoàn tất 2 mục trên

---

## IV. THỨ TỰ ƯU TIÊN BẮT BUỘC (KHÓA CỨNG)

Trí Tâm 15 **chỉ được xử lý theo thứ tự**:

1. HARD STOP  
2. DECISION TRACE  
3. REPRODUCIBILITY  

❌ Không xử lý:
- Guardrail Mode
- Adversarial Cases
- Tối ưu hiệu năng

cho tới khi **3 mục trên hoàn tất**.

---

## V. QUY ĐỊNH BÁO CÁO NGƯỢC (BẮT BUỘC)

Sau mỗi mục xử lý xong, Trí Tâm 15 phải gửi **01 báo cáo riêng**.

### Cấu trúc báo cáo phản hồi bắt buộc:

TÊN MỤC ĐÃ XỬ LÝ:

ĐÃ LÀM ĐƯỢC GÌ:

...

CHƯA LÀM ĐƯỢC GÌ:

...

BẰNG CHỨNG:

Ảnh log / file log / output mẫu

ĐÁNH GIÁ MỨC ĐỘ:

Đạt / Chưa đạt (theo tiêu chí giáo dục)


❌ Không báo miệng  
❌ Không gom nhiều mục trong một báo cáo  

---

## VI. QUYỀN QUYẾT ĐỊNH CUỐI

- Người viết báo cáo: **Không có quyền duyệt**
- Người xử lý kỹ thuật: **Không có quyền quyết định sử dụng**
- Quyền quyết định cuối: **Thầy Thắng**

Dựa trên:
- Báo cáo
- Bằng chứng
- Mức độ an toàn giáo dục

---

## VII. GHI CHÚ LỊCH SỬ

- Báo cáo này được lập tại thời điểm Phase01_V6_1
- Dùng làm tài liệu tham chiếu cho các Phase sau
- Không chỉnh sửa nội dung gốc



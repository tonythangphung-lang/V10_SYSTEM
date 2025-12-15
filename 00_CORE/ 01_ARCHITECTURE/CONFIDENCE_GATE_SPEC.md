1. Vai trò

Confidence Gate là bộ não quyết định:

Ca nào dừng ở Phase 1

Ca nào chuyển sang 4V10

Gate không xử lý nội dung, chỉ đánh giá rủi ro.

2. Input của Gate

Từ Phase 1:

confidence_score

error_flags

structural_signals

execution_trace

3. Điều kiện kích hoạt 4V10

4V10 đƯỢC GỌI KHI (ít nhất 1 điều đúng):

confidence < T_low

Mâu thuẫn logic nội tại

Hình học / lời giải viết tay phức

Ký hiệu toán bất thường

Phase 1 trả “không chắc”

4V10 KHÔNG ĐƯỢC GỌI KHI:

Bài đại trà

Ca dễ

Ca không đủ giá trị kinh tế

4. Quyền hạn Gate

Có quyền từ chối cả Phase 1 lẫn 4V10

Có quyền yêu cầu human review (hiếm)

5. Nguyên tắc thiết kế

Deterministic (không ngẫu nhiên)

Log đầy đủ

Không học tự động

Gate không được phép tiến hóa, chỉ được tinh chỉnh có kiểm soát.

6. Bảo mật

Không public

Không expose API

Chỉ core team & AI kế nhiệm truy cập

7. Vai trò chiến lược

Nếu Gate sai → hệ thống sụp
Nếu Gate đúng → hệ thống sống lâu hơn đối thủ

8. Kết luận

Confidence Gate là:

nơi phân định giữa thuật toán và trí tuệ.

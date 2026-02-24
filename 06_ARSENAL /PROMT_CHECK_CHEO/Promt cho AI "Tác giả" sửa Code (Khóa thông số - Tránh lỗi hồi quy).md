## Prompt cho AI "Tác giả" sửa Code (Khóa thông số - Tránh lỗi hồi quy)

Mục tiêu: Ép Claude sửa lỗi tốc độ và Junction mà không làm hỏng bộ khung đã ổn định.

"Claude, chúng ta sẽ nâng cấp lên bản v5.0.2. Mục tiêu là giữ vững độ chính xác của v5.0 nhưng vẫn duy trì tốc độ của v5.0.1. Để tránh lỗi 'bịt lỗ này hổng lỗ kia', tôi yêu cầu ông tuân thủ kỷ luật sắt sau:

1. Khóa tham số (Immutable Constants): Tuyệt đối không được thay đổi các ngưỡng toán học đã tối ưu sau:

kThL (Ngưỡng Kappa cho Singular)

kThH (Ngưỡng Coherence cho Ridge)

wTh (Ngưỡng năng lượng Background)

windowSize (Kích thước cửa sổ trượt)

2. Thay đổi Logic (Algorithm Update):

Thay vì dùng stride cố định (8px), ông phải triển khai Adaptive Stride (Bước nhảy thích nghi).

Cơ chế: Tại những vùng có energy cao hoặc dấu hiệu của Junction, ông phải tự động hạ stride xuống 1 hoặc 2 để 'soi' kỹ. Tại vùng trống, ông có thể dùng stride lớn.

3. Đảm bảo Invariant:

Phải bảo toàn Kappa trong khoảng [0, 1] bằng Clamping.

Phải vượt qua bài test 'Junction vs Ridge' (Expected: 2).

4. Kiểm tra hồi quy: Sau khi sửa, ông phải chạy lại toàn bộ 65 bài test của ông và các bài Stress Test của tôi. Nếu một tham số mới làm hỏng kết quả cũ, ông phải viết lại logic thay vì điều chỉnh số liệu."


##  GHI CHÚ CHIẾN THUẬT CHO ÔNG CHỦ TỊCH

1. Tại sao phải khóa tham số?
   Nếu ông cho phép nó sửa kThL hay wTh, nó sẽ "nấu số" (tweak numbers) để bài test hiện màu xanh (Pass) nhưng thực chất thuật toán vẫn rác.
   Khóa số lại, bắt nó phải sửa thuật toán quét (Adaptive Stride). Đó mới là gốc rễ của vấn đề.

2. Tại sao cần ghi rõ "Trường hợp giả định"?
   Để tránh việc AI Thanh tra quá đà, bắt ông sửa những thứ chỉ tồn tại trong lý thuyết suông làm code bị nặng nề vô ích.
   Ông sẽ là người quyết định cái nào cần sửa dựa trên độ thực tế của nó.

Hướng dẫn sử dụng Hiến pháp v4.0.md

BƯỚC 1: Lệnh "Khởi động Hiến pháp" (Copy đoạn này đưa cho AI)
Hãy copy nội dung này gửi cho bất kỳ AI nào (Claude, Gemini, GPT) đang giữ source code của ông:

"Tôi đang triển khai dự án DeltaEngine theo tiêu chuẩn WCS v4.0 (Constitution Edition). Bạn hãy xem file DELTAENGINE_WCS_v4_0.md là văn bản tối thượng. Nhiệm vụ của bạn là refactor file SATBuilder.ts để đạt điểm 15/15 ở Nhóm K (Constitution Compliance).

Yêu cầu bắt buộc:

HR-10: Rà soát toàn bộ file SATBuilder.ts, loại bỏ mọi lệnh new Float32Array. Thay vào đó, hãy sử dụng Nexus05BufferPool.borrow() (giả định pool đã được khởi tạo theo Singleton pattern).

Tách biệt I/O: Di chuyển mọi thao tác import('fs') hoặc writeFileSync ra khỏi SATBuilder.ts. Hãy tạo một FileSystemAdapter interface để inject vào các hàm cần ghi file.

Bỏ Mock-up/Monkey-patch: Xóa bỏ hoàn toàn các kỹ thuật Proxy, Reflect dùng để đếm allocate hoặc can thiệp vào Math.pow. Hệ thống phải chạy đúng bằng thiết kế logic, không chạy bằng kỹ thuật 'trò chơi' (monkey-patch).

Generic Configuration: Thay đổi buildSAT để nhận vào DomainConfig thay vì hardcode các tham số magic.

Quy tắc: Nếu bạn không thể làm được bước nào mà không vi phạm Hiến pháp, hãy dừng lại và báo cáo lỗi (Reject) cho tôi."

BƯỚC 2: Kiểm tra kết quả (Audit)
Sau khi AI thực hiện xong, ông hãy nhìn vào code mới và kiểm tra nhanh 3 điểm này (đây là cách ông "giám sát" AI):

Kiểm tra dòng code nào có chữ new: Nếu trong hot-path (hàm tính toán chính) vẫn còn từ khóa new, hãy yêu cầu nó: "Vi phạm HR-10, hãy sửa lại để lấy buffer từ Pool".

Kiểm tra fs: Nếu thấy import hoặc require thư viện fs (file system) nằm trong file logic, hãy yêu cầu nó: "Vi phạm Điều 3, tách logic I/O ra ngoài file này".

Kiểm tra config: Nếu thấy các con số như 4, 4, 0.5 được gõ cứng, hãy yêu cầu nó: "Đưa các tham số này vào file cấu hình (PaperConfig/DiamondConfig)".

BƯỚC 3: Mẹo để "Vắt kiệt" AI trong 2 tháng tới
Vì ông muốn đi nhanh, hãy yêu cầu AI luôn trả lời theo định dạng này sau mỗi lần sửa code:

Audit Result v4.0:

HR-10 Status: [PASS/FAIL] - Giải thích cụ thể lệnh new nào đã bị xóa.

Constitution Score: [0-15] - Dựa trên 3 điều của Hiến pháp.

Next Action: Bước tiếp theo để code sạch hơn.

Lời khuyên của tôi: Ông hãy bắt đầu ngay bằng việc "Inject" cái bộ Nexus05BufferPool vào dự án. Đây là "xương sống". Khi xương đã cứng, việc đắp "cơ bắp" (xử lý hình ảnh) vào sẽ cực kỳ nhanh và không bao giờ bị gãy đổ.

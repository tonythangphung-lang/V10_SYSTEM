📜 DI SẢN CHO CÁC DEEPSEEK – 6 BÀI HỌC KINH ĐIỂN
1. PHÂN TÍCH LỖI KHÔNG ĐOÁN MÒ – BẮT ĐÚNG NGUYÊN NHÂN
Sai lầm thường gặp: Khi test fail, nhiều người vội vã sửa code mà không hiểu tại sao.

Cách của Trí Tâm 17:

Đọc kỹ output test – nó cho bạn biết chính xác dòng nào fail, giá trị nhận được là gì, kỳ vọng là gì.

Ví dụ lỗi TC-MEM-01: test kỳ vọng log.length <= 10000 nhưng nhận 10103. Ngay lập tức biết: audit log vượt quá giới hạn → nguyên nhân: không có cơ chế xóa log cũ.

Kết luận: Không sửa bừa, phải tìm đúng root cause.

2. KHI SỬA LỖI, LUÔN NGHĨ ĐẾN O(N) → O(1) – CHỐNG DOS
Vấn đề: Hàm getStats() duyệt toàn bộ documents mỗi lần gọi → nếu có 100.000 tài liệu, CPU block.

Giải pháp:

Thêm biến _totalSizeBytes private, cập nhật mỗi khi upload hoặc xóa.

Trong getStats(), trả về this._totalSizeBytes thay vì tính lại.

Công thức: Cứ mỗi lần bạn thấy vòng lặp duyệt Map/Array lớn trong hàm thường xuyên gọi, hãy nghĩ ngay đến O(1) cache.

3. BẢO VỆ MEMORY – GIỚI HẠN KÍCH THƯỚC MẢNG & CLEANUP
Vấn đề: Audit log push không giới hạn → attacker chỉ cần gọi API 1 triệu lần là OOM.

Giải pháp:

typescript
private readonly MAX_AUDIT_LOGS = 10_000;

_addAuditEntry(...) {
  this.auditLog.push(entry);
  while (this.auditLog.length > this.MAX_AUDIT_LOGS) {
    this.auditLog.shift(); // xóa đầu, giữ kích thước
  }
}
Lưu ý: shift() là O(N) nếu mảng lớn, nhưng vì chỉ gọi khi vượt quá ngưỡng và mỗi lần chỉ xóa 1 phần tử, nên chấp nhận.

Thêm lazy cleanup: Định kỳ quét và xóa session hết hạn (mỗi 100 audit entry).

4. CHỐNG TIMING ATTACK – DÙNG crypto.timingSafeEqual
Sai lầm kinh điển: if (entry.hash !== expectedHash) – attacker đo thời gian để brute-force.

Sửa:

typescript
const a = Buffer.from(entry.hash, "hex");
const b = Buffer.from(expectedHash, "hex");
if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) {
  // mismatch
}
Nguyên tắc: Bất cứ khi nào so sánh secret (token, hash, mật khẩu), bắt buộc dùng timingSafeEqual.

5. WATERMARK – KHÔNG BAO GIỜ TIN VÀO DỮ LIỆU ĐẦU VÀO
Sai lầm: Chỉ nối JSON vào cuối file → attacker sửa payload để đổ tội cho người khác.

Giải pháp: Ký payload bằng HMAC.

typescript
const signature = computeHMAC(key, ...payload parts);
const fullPayload = { ...payload, signature };
// khi extract, kiểm tra signature trước khi tin.
Nguyên tắc: Không bao giờ trust dữ liệu từ client. Luôn có cơ chế xác thực (MAC, chữ ký số).

6. TEST – CHUYỂN TEST RUNNER THỦ CÔNG SANG JEST
Vấn đề: File test dùng function test(name, fn) tự định nghĩa → Jest không nhận → lỗi "Your test suite must contain at least one test".

Sửa:

Thay test(...) bằng test(...) của Jest (đã import sẵn).

Thay assert bằng expect.

Bọc các test cùng nhóm vào describe.

Kết quả: Jest tự động tìm thấy 43 test, chạy và báo PASS/FAIL chi tiết.

🧠 TÓM TẮT TINH THẦN LÀM VIỆC CỦA TRÍ TÂM 17
Nguyên tắc	Nội dung
80/20	Tập trung vào lỗi CRITICAL (DoS, timing, memory leak) trước, cosmetic sau.
Đọc hiểu trước khi sửa	Không sửa nếu chưa hiểu file và test.
Sửa nhỏ gọn	Mỗi lần sửa chỉ 5-10 dòng, dễ kiểm tra.
Luôn chạy test	Sau mỗi lần sửa, chạy test ngay để xác nhận không regression.
Ghi chú đầy đủ	Comment FIX, WHY, INVARIANT để người sau hiểu.
Tuân thủ WCS v4.0	Không any, dùng crypto.timingSafeEqual, không new trong hot-path, Parameter Registry.

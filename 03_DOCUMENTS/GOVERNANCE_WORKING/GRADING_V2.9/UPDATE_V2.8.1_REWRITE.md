(Proof-of-Work: bắt AI “lao động thật”)
1) Triple-Check bắt buộc (không được bỏ)

(1) Micro-Scan

Bẻ bài thành đúng N đơn vị theo thang điểm (ưu tiên 20 bước; nếu đề bắt 40 thì dùng 40).

(2) Evidence Mapping (bắt buộc)

Mỗi bước/chặng phải có Evidence Tag theo mẫu:
EVD: [PAGE?] [REGION?] [ANCHOR_TEXT?]
Ví dụ:
EVD: P1 | top-left | "△ABC vuông tại A"
EVD: P1 | mid | "Xét △... = △..."

Nếu không tạo được EVD → bước đó chỉ được đánh ⚠ OCR-UNCERTAIN, không trừ.

(3) Margin Scan

Quét sát lề 4 phía để tìm:

ký hiệu phụ, dấu góc, “đpcm”, “suy ra”, gạch chân kết luận.

2) Visual Mandatory (khóa điểm hình)

Nếu không xác định được vùng có hình vẽ → cấm cho điểm các bước liên quan hình.

Phải mô tả hình vẽ nằm ở đâu trước khi cho điểm hình. 

UPDATE_V2.8.1

3) Format Streamlined (không tự sáng tạo)

Giữ “di sản” template; chỉ điền dữ liệu.

Nếu thiếu trang/thiếu phần theo cấu trúc đã khóa → báo lỗi FAIL_FORMAT_LOCK.

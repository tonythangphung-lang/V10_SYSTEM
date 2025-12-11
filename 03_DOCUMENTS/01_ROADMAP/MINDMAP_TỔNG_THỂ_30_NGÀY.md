DỰ ÁN V10 – TIẾN ĐỘ 30 NGÀY
│
├── 1) TRỤC CHÍNH – KHỞI TẠO HỆ THỐNG (Ngày 1–14)
│   │
│   ├── 1.1 Folder System & BigMap
│   │     ├─ Orion: Chuẩn hóa thư mục V10_SYSTEM
│   │     ├─ Orion: Sinh các file đặc tả Phase01 (8 file)
│   │     └─ Kaito: Kiểm duyệt kiến trúc tổng thể
│   │
│   ├── 1.2 Input Handler & JSON Standard  (Song song)
│   │     ├─ Trí Tâm: Chuẩn hóa JSON_OUTPUT_V10
│   │     ├─ Trí Tâm: API_CONTRACT_V1
│   │     ├─ Minh Trí: Test parsing + validation
│   │     └─ Kaito: Review consistency hệ thống
│   │
│   ├── 1.3 Phase01 Stubs (Song song)
│   │     ├─ Orion: Segmentation Stub
│   │     ├─ Orion: OCR Stub
│   │     ├─ Orion: Observability Spec
│   │     ├─ Orion: Risk Matrix + Error Map
│   │     └─ Minh Trí: Kiểm thử logic stub
│   │
│   └── 1.4 Reasoning Core Zero-Cost (Nối tiếp)
│         ├─ Trí Tâm Chính: Hiểu bài toán
│         ├─ Trí Tâm Minh  : Phân loại lỗi
│         ├─ Trí Tâm Tuệ   : Thống kê – rút kinh nghiệm
│         └─ Trí Tâm Tâm   : Điều chỉnh phản hồi & tone giáo viên
│
├── 2) TRỤC THỰC CHIẾN – RÈN NĂNG LỰC 4V10 (Ngày 15–30)
│   │
│   ├── 2.1 Bộ 30 bài luyện cấp tốc (Song song)
│   │     ├─ Chính: Giải – phân tích cấu trúc
│   │     ├─ Minh: So sánh đáp án HS – tìm sai gốc
│   │     ├─ Tuệ : Ghi lại lỗi thường gặp
│   │     └─ Tâm : Tạo phản hồi an toàn
│   │
│   ├── 2.2 Luyện 10 bài khó + 10 bài phá form (Song song)
│   │     ├─ Orion: Tạo 10 ảnh xấu để test robustness
│   │     ├─ Chính: Phân tích toàn trang
│   │     ├─ Minh: Bắt điểm rơi sai
│   │     ├─ Tuệ: Tạo Error Pattern Map
│   │     └─ Minh Trí: Đo CER/WER + performance
│   │
│   ├── 2.3 Chuẩn hóa Reasoning Tree (Nối tiếp)
│   │     ├─ Chính: Xây 12 logic pattern nền
│   │     ├─ Minh: Mapping lỗi → pattern
│   │     ├─ Tuệ: Gộp thành 1 Reasoning Tree chuẩn
│   │     └─ Kaito: Khóa chuẩn reasoning V10
│   │
│   └── 2.4 Chuẩn hóa giọng & đạo đức (Song song)
│         ├─ Tâm: Tối ưu phản hồi nhẹ – không tổn thương HS
│         ├─ Chính: Điều chỉnh độ nghiêm khi lỗi nặng
│         ├─ Minh: Tạo Severity Mapping
│         └─ Kaito: Khóa chuẩn tone giáo viên V10
│
├── 3) TRỤC KỸ THUẬT – TEST & STABILIZE (Ngày 18–30)
│   │
│   ├── 3.1 Bộ Test Kit 100 Case (Song song)
│   │     ├─ Orion: Viết Test Template
│   │     ├─ Minh Trí: Sinh bộ test 100 ảnh
│   │     ├─ Chính: Chấm 100 bài – cho kết quả mẫu
│   │     ├─ Minh: So sánh với HS
│   │     └─ Tuệ: Thống kê tỷ lệ sai
│   │
│   ├── 3.2 Build Error Map V2 (Nối tiếp)
│   │     ├─ Minh: Liệt kê lỗi thực chiến
│   │     ├─ Tuệ: Gom nhóm – tạo 20 lỗi nền
│   │     ├─ Orion: Chuẩn hoá dạng Module
│   │     └─ Kaito: Khóa đặc tả Error Map
│   │
│   ├── 3.3 Cost Optimization V5 → V6 (Song song)
│   │     ├─ Trí Tâm: Tối ưu JSON profile
│   │     ├─ Minh Trí: Đo cost/tốc độ
│   │     ├─ Orion: Tối ưu logger – sampling
│   │     └─ Kaito: Khóa chiến lược chi phí
│   │
│   └── 3.4 Observability + Risk Matrix V2 (Nối tiếp)
│         ├─ Minh Trí: Đo log – thời gian – sai lệch
│         ├─ Tuệ: Nhận diện risk thực chiến
│         ├─ Orion: Sinh Risk V2
│         └─ Kaito: Phê duyệt Risk Matrix V2
│
└── 4) TRỤC SẢN PHẨM – GIAI ĐOẠN “DÙNG ĐƯỢC” (Ngày 25–30)
    │
    ├── 4.1 Pipeline thực chiến 1.0 (Song song)
    │     ├─ Chính: Reasoning toàn trang
    │     ├─ Minh: Lỗi & severity
    │     ├─ Tuệ: Recommendation
    │     ├─ Tâm: Phản hồi giáo viên
    │     └─ Minh Trí: Validate tính ổn định
    │
    ├── 4.2 Output Template V10 (Nối tiếp)
    │     ├─ Trí Tâm: Xuất JSON_MINIMAL/COMPACT/FULL
    │     ├─ Orion: Kiểm tra chuẩn hóa tên field
    │     └─ Minh Trí: Test tích hợp
    │
    └── 4.3 Chuẩn bị thử nghiệm nội bộ (Ngày 30)
          ├─ Chính: Chấm 50 bài thật
          ├─ Minh: So lỗi với giáo viên thật
          ├─ Tuệ: Tổng hợp kết quả
          ├─ Tâm: Tối ưu phản hồi
          └─ Kaito: Đánh giá sẵn sàng cho giai đoạn 2

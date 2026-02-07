```plaintext

V10_INTELGRADE_FINAL/
├── .github/ workflows/    # Tự động hóa việc kiểm tra code
├── client/                # NƠI CHỨA CODE GEMINI V3 (Frontend React)
│   ├── public/
│   └── src/               # Nơi đặt index.tsx và App.tsx mới
├── server/                # NƠI CHỨA CODE DEEPSEEK (Backend Python)
│   ├── api/               # Các cổng kết nối JSON
│   ├── core/              # Thuật toán chấm điểm AI sạch
│   └── models/            # Các file AI model
├── docs/                  # Tài liệu hướng dẫn sử dụng cho khách hàng
└── README.md              # Bản giới thiệu dự án thương mại

CHI TIẾT THƯ MỤC

PHASE01_V6_1/
├── public/              # Chứa các tài nguyên tĩnh như Logo, Icon
├── src/                 # "Trái tim" của ứng dụng
│   ├── assets/          # Chứa hình ảnh, font chữ nội thất nhập khẩu
│   ├── components/      # Chứa các mảnh ghép nhỏ (Sidebar, StatCard, v.v.)
│   │   ├── common/      # Các nút, ô nhập liệu dùng chung
│   │   ├── dashboard/   # Các mảnh ghép riêng cho trang chủ
│   │   └── studio/      # Các mảnh ghép cho khu vực chấm bài
│   ├── hooks/           # Các logic xử lý sự kiện (Click, Zoom, v.v.)
│   ├── services/        # Nơi gọi API sang phía Python (DeepSeek lo)
│   ├── types/           # Định nghĩa cấu trúc dữ liệu để tránh lỗi #31
│   ├── utils/           # Các hàm bổ trợ (tính điểm, định dạng ngày tháng)
│   ├── App.tsx          # Tầng điều hướng chính
│   └── index.tsx        # Điểm bám khởi đầu
├── index.html           # File móng mà bạn vừa tạo
├── package.json         # Danh sách "vật liệu xây dựng" (thư viện)
└── tailwind.config.js   # Cấu hình màu sắc Deep Indigo

```

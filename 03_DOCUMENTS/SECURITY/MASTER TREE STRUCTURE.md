## MASTER TREE STRUCTURE

```Plaintext
📦 INTELGRADE_EMPIRE
├── 📄 .env                         # Chìa khóa vạn năng (API Keys, DB Pass)
├── 📄 docker-compose.yml           # Lệnh triệu hồi cả đế chế
├── 📄 init_folders.py              # File chạy để tạo nhanh thư mục
├── 📄 STRATEGY_MAP.md              # Bản hiến pháp của dự án
│
├── 📂 backend/                     # TẦNG ĐIỀU PHỐI (FastAPI)
│   ├── 📂 app/
│   │   ├── 📂 api/                 # Các cổng tiếp nhận (grading, auth, video)
│   │   ├── 📂 core/                # Cấu hình hệ thống (config.py, security.py)
│   │   ├── 📂 db/                  # Kết nối Cơ sở dữ liệu
│   │   ├── 📂 models/              # Định nghĩa bảng dữ liệu (User, Student, Grade)
│   │   ├── 📂 schemas/             # Kiểm tra dữ liệu vào/ra
│   │   ├── 📂 services/            # Logic xử lý chính (grading_service, telegram_service)
│   │   └── 📂 utils/               # Công cụ phụ trợ (logger, file_handler)
│   ├── 📂 storage/                 # Kho chứa tạm (Ảnh bài tập, PDF kết quả)
│   └── 📄 main.py                  # Điểm khởi chạy Backend
│
├── 📂 superbrain/                  # TẦNG TRÍ TUỆ (Engine 4V10)
│   ├── 📂 core_modules/            # Phase 01 & 02 (Xử lý ảnh & OCR)
│   ├── 📂 v6_zero_cost/            # Các module chạy miễn phí
│   ├── 📂 prompts/                 # Bản thiết kế "Thần chú" (grading_prompts.py)
│   └── 📄 interface.py             # Cổng giao tiếp với Backend
│
├── 📂 frontend/                    # TẦNG GIAO DIỆN (React)
│   ├── 📂 src/
│   │   ├── 📂 api/                 # Nơi gọi xuống Backend
│   │   ├── 📂 components/          # Các mảnh giao diện (Button, Card, Table)
│   │   └── 📂 pages/               # Các trang chính (Dashboard, Grading)
│   └── 📄 App.js                   # Luồng giao diện chính
│
└── 📂 ecosystem/                   # TẦNG TỰ ĐỘNG HÓA & VẬN HÀNH
    ├── 📂 make_blueprints/         # Lưu backup kịch bản Make.com
    └── 📂 telegram_bot/            # Cấu hình menu & lệnh của Bot
```

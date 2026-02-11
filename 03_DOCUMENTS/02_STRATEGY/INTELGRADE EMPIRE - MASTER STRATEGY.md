# 🏛️ INTELGRADE EMPIRE - MASTER STRATEGY

## 🎯 TẦM NHÌN (VISION)
Xây dựng hệ sinh thái giáo dục tự động hóa toàn diện. Giải phóng giáo viên khỏi các tác vụ thủ công (chấm bài, lưu trữ video) và mang lại phản hồi cá nhân hóa cao nhất cho học sinh thông qua Engine 4V10.

## 🏗️ CẤU TRÚC HỆ THỐNG (ARCHITECTURE)
Dự án được phân tách thành 5 lớp (Layers) độc lập:
1. **Frontend (React):** Dashboard quản lý và giao diện upload bài tập.
2. **Backend (FastAPI):** Hệ thần kinh điều phối dữ liệu và quản lý User/Database.
3. **Superbrain (Engine 4V10):** Trí tuệ cốt lõi thực hiện chấm điểm 3 giai đoạn (Phase 01/02/03).
4. **Automation (Make.com):** Dây chuyền tự động hóa Video (Zoom -> YouTube/Bunny).
5. **Communication (Telegram Bot):** Kênh tương tác thời gian thực với Học sinh & Giáo viên.

## 🏗️ QUY HOẠCH TỔNG THỂ (SYSTEM LANDSCAPE)

Dự án được thiết kế theo mô hình Phân lớp (Layered Architecture) để đảm bảo tính module hóa và khả năng mở rộng:
```plaintext
📦 INTELGRADE_EMPIRE/
├── 🌍 [LAYER 1] GIAO DIỆN (Frontend - React)
│   └── Vai trò: Cổng tiếp nhận bài tập & Bảng điều khiển của Giáo viên.
│
├── 🛰️ [LAYER 2] ĐIỀU PHỐI (Backend - FastAPI)
│   └── Vai trò: Bộ não chỉ huy, quản lý Database, điều hướng dữ liệu sang AI.
│
├── 🧠 [LAYER 3] TRÍ TUỆ CỐT LÕI (Superbrain - Engine 4V10)
│   ├── Phase 01: Signal Gate (Lọc & Phân loại)
│   ├── Phase 02: Stabilization (Chuẩn hóa tín hiệu)
│   └── Phase 03: Judgement V12 (Chấm điểm & Phản biện)
│
├── 🤖 [LAYER 4] TỰ ĐỘNG HÓA (Automation - Make/Telegram/Bunny)
│   └── Vai trò: Dây chuyền tải video, lưu trữ và trả kết quả tự động.
│
└── 🗄️ [LAYER 5] HẠ TẦNG (Infrastructure - Docker/DB)
    └── Vai trò: Nơi lưu trữ vĩnh viễn toàn bộ dữ liệu của Đế chế.
```

## 👥 PHÂN VAI AI (AI ROLES)
- **Nhóm A (Architect):** Thiết kế cấu trúc, quản lý `.env` và `docker-compose`.
- **Nhóm B (Coder):** Thực thi mã nguồn Python/React theo chuẩn Module.
- **Nhóm C (Prompt Engineer):** Kỹ sư ngôn ngữ, nạp linh hồn cho 4V10 qua `grading_prompts.py`.
- **Nhóm D (Automation):** Kết nối API và quản lý luồng tự động hóa bên ngoài.

## 📜 NGUYÊN TẮC CỘNG TÁC
- Luôn đọc file `config.py` để lấy API Key, không được Hard-code.
- Mọi code mới phải tuân thủ cấu trúc thư mục đã định sẵn.
- Prioritize: **Security -> Accuracy -> Speed.**

## CÂY THƯ MỤC CỦA DỰ ÁN
Các AI tham gia dự án BẮT BUỘC tuân thủ sơ đồ này. Không tự ý tạo thư mục ngoài quy hoạch.
```plaintext
📦 INTELGRADE_EMPIRE
├── 📄 .env                         # Chìa khóa vạn năng (API Keys, Secrets)
├── 📄 docker-compose.yml           # Triệu hồi toàn bộ hệ thống
├── 📄 STRATEGY_MAP.md              # Bản hiến pháp & Cấu trúc dự án
│
├── 📂 backend/                     # TẦNG ĐIỀU PHỐI (FastAPI)
│   ├── 📂 app/
│   │   ├── 📂 api/                 # Endpoint: auth, grading, videos
│   │   ├── 📂 core/                # config.py, security.py
│   │   ├── 📂 db/                  # session.py, base.py
│   │   ├── 📂 models/              # DB Tables (User, Student, Grade)
│   │   ├── 📂 schemas/             # Pydantic (Data Validation)
│   │   ├── 📂 services/            # Logic: grading_service, telegram_service
│   │   └── 📂 utils/               # Logger, File Handlers
│   └── 📄 main.py                  # Điểm khởi chạy hệ thống
│
├── 📂 superbrain/                  # TẦNG TRÍ TUỆ (Engine 4V10)
│   ├── 📂 core_modules/            # Phase 01 & 02 (Vision & OCR)
│   ├── 📂 prompts/                 # Linh hồn: grading_prompts.py
│   └── 📄 interface.py             # Cổng kết nối Backend <-> AI
│
├── 📂 frontend/                    # TẦNG GIAO DIỆN (React)
│   ├── 📂 src/
│   │   ├── 📂 api/                 # Axios Client
│   │   ├── 📂 components/          # UI Reusable components
│   │   └── 📂 pages/               # Dashboard, Grading page
│   └── 📄 App.js
│
└── 📂 ecosystem/                   # TẦNG VẬN HÀNH (Make/Telegram)
    ├── 📂 make_blueprints/         # Backup kịch bản Make.com
    └── 📂 telegram_bot/            # Cấu hình Bot & Lệnh
```
## 📝 Ghi chú cho toàn đội AI:

Tuyệt đối không Hard-code: Mọi thông tin nhạy cảm phải lấy từ backend/app/core/config.py (Nhóm A quản lý).

Tính đóng gói: Engine AI trong superbrain/ phải hoạt động độc lập, chỉ giao tiếp qua interface.py.

Tên file: Sử dụng snake_case cho Python (backend/superbrain) và camelCase hoặc PascalCase cho Frontend.

## 🛠️ TIÊU CHUẨN THỰC THI CHẶT CHẼ (STRICT EXECUTION STANDARDS)

### 1. LUỒNG GIAO TIẾP (COMMUNICATION FLOW)
- **Chiều xuôi:** User -> Frontend -> Backend -> Superbrain (AI) -> Google API.
- **Chiều ngược:** Google API -> Superbrain (Parser) -> Backend (Save DB) -> Frontend/Telegram.
- *Tuyệt đối không gọi API AI trực tiếp từ Frontend.*

### 2. ĐỊNH DẠNG DỮ LIỆU (DATA FORMAT)
- Mọi kết quả từ Layer 3 phải trả về định dạng **JSON** có cấu trúc trước khi được Layer 2 chuyển đổi thành PDF hoặc tin nhắn Telegram.

### 3. QUY TẮC LƯU TRỮ (STORAGE RULES)
- **Ảnh bài tập:** `storage/uploads/YYYY/MM/DD/filename.jpg`
- **Kết quả PDF:** `storage/results/student_id/filename.pdf`
- Backend phải quản lý đường dẫn file trong Database để truy xuất nhanh.

### 4. NGUYÊN TẮC FRONTEND (UI/UX PRINCIPLE)
- Sử dụng **Tailwind CSS** để đồng bộ giao diện.
- Mọi màn hình phải có trạng thái `Loading` khi chờ AI chấm bài (tránh người dùng tưởng máy treo).

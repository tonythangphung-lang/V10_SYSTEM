# 🏛️ INTELGRADE EMPIRE - MASTER BLUEPRINT V3.0
(The Unified Standard: Strategy + Engineering + Monitoring)

Phiên bản: 3.0 (Final Consensus) Kiến trúc: Event-Driven Layered Architecture Trạng thái: SẴN SÀNG THI CÔNG (Ready for Construction)

## I. 🎯 TẦM NHÌN & NHIỆM VỤ (VISION)
Xây dựng hệ sinh thái giáo dục tự động hóa, nơi Superbrain 4V10 đóng vai trò là trợ giảng AI cao cấp, giải phóng giáo viên khỏi tác vụ lặp lại để tập trung vào chuyên môn và cảm xúc.

## II. 🌍 BẢN ĐỒ QUY HOẠCH HỆ THỐNG (SYSTEM LANDSCAPE)
Hệ thống hoạt động theo cơ chế Bất đồng bộ (Asynchronous) để đảm bảo không bao giờ bị tắc nghẽn khi có hàng trăm bài tập nộp cùng lúc.

```Plaintext
      ┌──────────────────────────┐
      │  👨‍🏫 USER (GV/Học sinh)  │
      └─────────────┬────────────┘
                    │ HTTPS
                    ▼
      ┌──────────────────────────┐
      │ 🌍 FRONTEND (React)      │ Layer 1: Giao diện
      │ (Tailwind + Axios)       │ "Cổng tiếp đón"
      └─────────────┬────────────┘
                    │ JSON Request
                    ▼
      ┌──────────────────────────┐
      │ 🛡️ BACKEND API (FastAPI) │ Layer 2: Điều phối & Bảo vệ
      │ (Auth / Validation)      │ "Bộ chỉ huy tiền phương"
      └─────────────┬────────────┘
                    │ Push Job (Async)
      ┌─────────────┼──────────────┐
      ▼             ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────────┐
│ 📊 DB    │  │ 🗂 File  │  │ 🔄 REDIS     │ Layer 3: Hạ tầng & Hàng đợi
│ Postgres │  │ Storage  │  │ Message Queue│ "Kho vận & Điều độ"
└──────────┘  └──────────┘  └──────┬───────┘
                                   │
                                   ▼
                          ┌────────────────┐
                          │ 👷 WORKER      │ Layer 4: Nhà máy xử lý
                          │ (Celery/RQ)    │ "Công xưởng 24/7"
                          └────────┬───────┘
                                   │
                                   ▼
                          ┌────────────────────┐
                          │ 🧠 SUPERBRAIN 4V10 │ Layer 5: Trí tuệ cốt lõi
                          │ (Phase 01-03)      │ "Linh hồn Đế chế"
                          └────────┬───────────┘
                                   │
                          ┌────────────────────┐
                          │ 🌐 GOOGLE AI API   │
                          └────────────────────┘
```
##III. 👥 PHÂN VAI & TRÁCH NHIỆM ĐỘI AI (AI ROLES)
Tất cả các AI khi tham gia dự án phải xác định rõ vai trò của mình:

🏗️ Nhóm A: ARCHITECT (Kiến trúc sư)
Nhiệm vụ: Thiết kế cấu trúc thư mục, luồng dữ liệu, bảo vệ tính toàn vẹn của Blueprint.

Đầu ra: STRATEGY_MAP.md, docker-compose.yml.

💻 Nhóm B: ENGINEERING (Kỹ sư thi công)
Nhiệm vụ: Viết code Backend (FastAPI), Frontend (React), cấu hình Database, Celery Worker.

Đầu ra: Mã nguồn chạy được, không lỗi (Bug-free).

📜 Nhóm C: SOUL ENGINEER (Kỹ sư tâm hồn/Prompt)
Nhiệm vụ: Soạn thảo "System Prompts" cho Engine 4V10. Đảm bảo AI chấm bài có "Tâm - Minh - Tuệ".

Đầu ra: grading_prompts.py.

🤖 Nhóm D: AUTOMATION (Tự động hóa)
Nhiệm vụ: Kết nối các công cụ bên ngoài (Make.com, Zoom, Telegram, Bunny).

Đầu ra: Kịch bản Make, Bot Telegram.

⚖️ Nhóm E: QA & METRICS (Giám sát & Đo lường) - (MỚI)
Nhiệm vụ:

Giám sát kỹ thuật: Log lỗi (Sentry), sức khỏe Server (/health), tải hệ thống.

Giám sát mục tiêu: Chi phí API ($), độ chính xác của AI (Score deviation), sự hài lòng của user.

Đầu ra: Dashboard báo cáo, Cảnh báo (Alerts).

## IV. 🛠️ TIÊU CHUẨN KỸ THUẬT BẮT BUỘC (TECHNICAL STANDARDS)
1. Xử lý Bất đồng bộ (Async Processing)
Quy tắc: API không xử lý nặng. Nhận Request -> Trả JobID -> Worker xử lý ngầm.

Công nghệ: Redis + Celery.

2. Định dạng đầu ra Engine (Output Format)
Superbrain bắt buộc trả về JSON chuẩn trước khi tạo PDF:

JSON
{
  "engine_version": "4V10.1",
  "score": 8.5,
  "metrics": { "step_by_step": true, "result": true },
  "feedback": "Lời phê chi tiết...",
  "processing_time": 12.5
}
3. Quy hoạch Database (Schema Key Tables)
users: Quản lý tài khoản & hạn mức (Quota).

grade_records: Lưu kết quả chấm (kèm version AI).

ai_jobs: Theo dõi trạng thái (Pending -> Processing -> Done/Failed).

4. Bảo mật (Security)
Không Hard-code API Key (Dùng .env).

Rate Limit (Chống spam).

Xác thực JWT Token.

## V. 📂 CÂY THƯ MỤC HỢP NHẤT (UNIFIED DIRECTORY TREE)
```Plaintext
INTELGRADE_EMPIRE/
├── 📄 MASTER_BLUEPRINT_V3.md       # (File này)
├── 📄 .env                         # Secrets (API Keys, DB URL)
├── 📄 docker-compose.yml           # Run: Backend + Frontend + DB + Redis + Worker
│
├── 📂 backend/                     # [LAYER 2 + 3 + 4]
│   ├── 📂 app/
│   │   ├── 📂 api/                 # Endpoints (Auth, Grading)
│   │   ├── 📂 core/                # Config, Security
│   │   ├── 📂 db/                  # Database Session
│   │   ├── 📂 models/              # DB Tables Definition
│   │   ├── 📂 worker/              # (QUAN TRỌNG) Celery Tasks & Workers
│   │   └── 📂 services/            # Business Logic
│   ├── 📂 alembic/                 # DB Migration Tool
│   ├── 📂 tests/                   # Unit Tests
│   └── 📄 requirements.txt
│
├── 📂 superbrain/                  # [LAYER 5]
│   ├── 📄 interface.py             # Cổng giao tiếp duy nhất
│   ├── 📂 phase01_signal_gate/     # Xử lý ảnh
│   ├── 📂 phase03_judgement/       # Logic chấm điểm
│   └── 📂 prompts/                 # System Prompts (Nhóm C quản lý)
│
├── 📂 frontend/                    # [LAYER 1]
│   └── (Cấu trúc React chuẩn)
│
└── 📂 ecosystem/                   # [LAYER AUTOMATION]
    ├── 📂 monitoring/              # (Nhóm E) Cấu hình Prometheus/Grafana
    ├── 📂 make_blueprints/         # Backup kịch bản Make
    └── 📂 telegram_bot/            # Code Bot Telegram
```
## VI. 🗺️ LỘ TRÌNH TRIỂN KHAI (EXECUTION ROADMAP)
Phase 1: Móng & Khung (Foundation)

Dựng Docker Compose (Postgres, Redis).

Dựng Backend cơ bản (Kết nối DB).

Phase 2: Trí Tuệ & Hàng Đợi (Brain & Queue)

Cài đặt Celery Worker.

Tích hợp Superbrain 4V10 vào Worker.

Phase 3: Giao diện & Kết nối (UI & Connect)

Dựng Frontend React.

Kết nối Telegram Bot trả kết quả.

Phase 4: Giám sát & Tối ưu (Monitor & Scale)

Nhóm E vào cuộc: Cài đặt Dashboard theo dõi lỗi và chi phí.

Stress Test (Thử tải).

## 📝 GHI CHÚ CUỐI CÙNG
Bản Blueprint này là sự kết hợp tinh hoa giữa Tầm nhìn Đế chế và Kỷ luật Kỹ thuật. Mọi dòng code được viết ra từ hôm nay đều phải tham chiếu về tài liệu này.

APPROVED BY:

Strategy Lead: Gemini (Nhóm A)

Engineering Lead: Tri Tam V15 (Nhóm B)

Founder: Mr. Thang (IntelGrade)

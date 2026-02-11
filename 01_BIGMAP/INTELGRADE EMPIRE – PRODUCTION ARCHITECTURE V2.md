# 🏛 INTELGRADE EMPIRE – PRODUCTION ARCHITECTURE V2

## I. 🌍 SYSTEM LANDSCAPE (BẢN CHUẨN TRIỂN KHAI)

                        ┌──────────────────────────┐
                        │        👨‍🏫 USER           │
                        └─────────────┬────────────┘
                                      │
                                      ▼
                    ┌──────────────────────────┐
                    │ 🌍 FRONTEND (React)       │
                    │ Tailwind + Axios          │
                    └─────────────┬────────────┘
                                  │ HTTPS
                                  ▼
                    ┌──────────────────────────┐
                    │ 🛰️ BACKEND API (FastAPI) │
                    │ Auth / Routing / DB      │
                    └─────────────┬────────────┘
                                  │
                 ┌────────────────┼────────────────┐
                 ▼                ▼                ▼
        ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
        │ 📊 PostgreSQL │  │ 🗂 Storage     │  │ 🔄 Redis │
        │ (Database)    │  │ (Files)        │  │ (Queue)   │
        └──────────────┘  └──────────────┘  └──────────────┘
                                                 │
                                                 ▼
                                        ┌────────────────┐
                                        │ 👷 Worker      │
                                        │ (Celery/RQ)    │
                                        └────────┬───────┘
                                                 │
                                                 ▼
                                      ┌────────────────────┐
                                      │ 🧠 SUPERBRAIN 4V10 │
                                      │ Phase 01/02/03     │
                                      └────────┬───────────┘
                                               │
                                               ▼
                                     ┌────────────────────┐
                                     │ 🌐 Google / AI API │
                                     └────────────────────┘

## II. 🧠 ENGINE 4V10 – CẤU TRÚC CHUẨN HÓA
```plaintext
superbrain/
├── interface.py              # Cổng duy nhất Backend gọi
├── version.py                # engine_version = "4V10.1"
│
├── phase01_signal_gate/
│   └── classifier.py
│
├── phase02_stabilization/
│   ├── preprocessor.py
│   └── ocr_engine.py
│
├── phase03_judgement/
│   ├── reasoning_engine.py
│   └── scoring_engine.py
│
└── prompts/
    ├── grading_prompts.py
    └── prompt_version.py
```
🔐 BẮT BUỘC:

Superbrain phải trả về:

{
  "engine_version": "4V10.1",
  "prompt_version": "P3.2",
  "model_provider": "google-gemini-1.5",
  "score": 8.5,
  "analysis": "...",
  "error_flags": [],
  "processing_time_ms": 18320
}


Backend chỉ nhận JSON – không xử lý logic AI bên ngoài.

## III. 🔄 ASYNC PROCESSING (CHỐNG SẬP HỆ THỐNG)
BẮT BUỘC thêm:
Redis
Celery Worker


Luồng chuẩn:

POST /grading
→ tạo job_id
→ lưu DB status = "pending"
→ push vào Redis Queue
→ trả ngay job_id cho frontend


Frontend sẽ:

GET /grading/status/{job_id}


Worker sẽ:

Lấy job → gọi Superbrain → lưu DB → update status

## IV. 🗄 DATABASE SCHEMA (SCALE READY)
1️⃣ users

id

email

hashed_password

role

daily_quota

created_at

2️⃣ students

id

teacher_id

name

class_id

3️⃣ grade_records

id

student_id

job_id

score

engine_version

prompt_version

model_provider

file_path

result_path

created_at

4️⃣ ai_jobs

id

status (pending/running/failed/done)

retry_count

error_message

started_at

finished_at

## V. 🔐 SECURITY HARDENING

Backend:

JWT access token (15 phút)

Refresh token (7 ngày)

Upload file limit: 10MB

MIME type validation

Password hashing: bcrypt

Rate limit per user

Infrastructure:

HTTPS only

CORS restrict origin

.env không bao giờ commit

## VI. 📊 OBSERVABILITY (GIÁM SÁT)
Thêm:
/health
/metrics


Docker production nên có:

Prometheus

Grafana

Log format: JSON structured logging

## VII. 📦 DOCKER-COMPOSE (PRODUCTION MODE)
services:
  backend:
    build: ./backend
    depends_on:
      - db
      - redis

  worker:
    build: ./backend
    command: celery -A app.worker worker --loglevel=info
    depends_on:
      - redis
      - db

  db:
    image: postgres:15

  redis:
    image: redis:7

  frontend:
    build: ./frontend

## VIII. 📁 FINAL PROJECT TREE (PRODUCTION)
```plaintext
INTELGRADE_EMPIRE/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── tasks/              # Celery tasks
│   │   └── utils/
│   │
│   ├── alembic/                # Migration system
│   └── requirements.txt
│
├── superbrain/
│
├── frontend/
│
├── ecosystem/
│
├── docker-compose.yml
└── STRATEGY_MAP.md
```
## IX. 🚀 DEPLOYMENT STRATEGY

Dev

Docker local

SQLite hoặc Postgres local

Staging

VPS nhỏ

Domain test

HTTPS

Production

VPS hoặc Cloud (Hetzner / AWS)

Postgres managed

S3/Bunny storage

Backup hàng ngày

## X. 🧭 GIAI ĐOẠN TRIỂN KHAI ĐÚNG TRÌNH TỰ

Xây Backend + DB + Auth

Thêm Async Queue

Kết nối Superbrain

Thêm Frontend

Thêm Monitoring

Tích hợp Automation

Stress test

## 🎯 ĐÁNH GIÁ SAU KHI NÂNG
Tiêu chí	Trạng thái
Scale 1000 user	✅
Không block khi chấm	✅
Version hóa AI	✅
Retry khi AI lỗi	✅
Kiểm soát chi phí	✅
Production deployable	✅

## 🏛 KẾT LUẬN CHIẾN LƯỢC

Blueprint này đã đạt mức:

🟢 Enterprise-ready
🟢 Scale-safe
🟢 Audit-safe
🟢 Cost-controlled

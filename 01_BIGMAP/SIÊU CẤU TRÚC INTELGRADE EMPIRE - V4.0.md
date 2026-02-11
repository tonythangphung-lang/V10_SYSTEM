# 🏛️ SIÊU CẤU TRÚC INTELGRADE EMPIRE - V4.0 (SUPREME)

Hợp nhất: Chiến lược - Kỹ thuật thực thi - Quản trị rủi ro - Kiểm soát tài chính

## I. 🗺️ TỔNG QUAN KIẾN TRÚC PHÁO ĐÀI (SYSTEM LANDSCAPE)

Hệ thống được thiết kế theo mô hình Service-Oriented Architecture (SOA) kết hợp với Event-Driven (Hướng sự kiện) để đảm bảo tính sẵn sàng cao (High Availability).

1. Luồng dữ liệu (Data Pipeline) - "Xương sống của Đế chế"
Tiếp nhận (Ingress): Frontend (React) đẩy bài tập qua API Gateway.

Lọc & Chặn (Shield): API Gateway thực hiện RBAC (Phân quyền), Sanitization (Lọc file độc hại) và Cost Guard (Kiểm tra số dư API).

Xếp hàng (Dispatch): Request được băm thành Job và đẩy vào Redis Queue.

Sản xuất (Processing): Celery Workers bốc Job, gọi Superbrain 4V10.

Hậu kiểm (Verification): Phase 04 thực hiện tự soát lỗi (Self-check).

Lưu trữ & Phản hồi (Egress): Lưu kết quả vào Postgres, đẩy thông báo qua Telegram/Dashboard.

## II. 🧩 CHI TIẾT CÁC TẦNG THI CÔNG (DEEP DIVE LAYERS)

[LAYER 1 & 2] GIAO DIỆN & BỘ CHỈ HUY (FRONTEND & API GATEWAY)
Bảo mật đa lớp: * RBAC (Role-Based Access Control): Sử dụng JWT mở rộng để phân tầng quyền hạn. * SuperAdmin (Ông Thắng): Toàn quyền giám sát chi phí và log hệ thống. * Teacher: Quản lý lớp, cấu hình Prompt riêng, override điểm AI. * Student: Nộp bài, xem lịch sử tiến bộ.

File Sanitization: Dùng python-magic kiểm tra signature file (chống file thực thi giả dạng ảnh .jpg). Giới hạn 10MB/file.

Rate Limiting: Tích hợp SlowAPI để chặn tấn công Brute-force và tránh tình trạng một user spam làm nghẽn hàng đợi chung.

[LAYER 3 & 4] HÀNG ĐỢI & CÔNG XƯỞNG NGẦM (ASYNC WORKER)
Idempotency (Tính nhất quán): Mỗi Job nộp lên được gắn một idempotency-key. Nếu user nhấn nút nộp 2 lần, hệ thống chỉ xử lý 1 lần, tránh mất tiền API 2 lần.

Dead Letter Queue (DLQ): Khi một bài tập bị lỗi quá 3 lần (do API Google sập hoặc ảnh quá mờ), Job sẽ không bị xóa mà đẩy vào "Thùng rác thông minh" (DLQ) để Nhóm E (Giám sát) kiểm tra thủ công.

State Machine: Trạng thái bài tập đi theo lộ trình: PENDING -> UPLOADING -> PROCESSING -> VERIFYING -> COMPLETED/FAILED.

[LAYER 5] SIÊU NÃO BỘ SUPERBRAIN 4V10 (CORE AI)
Đây là nơi chứa "linh hồn" của IntelGrade. Chia làm 4 giai đoạn nội tại:

Phase 01 (Signal Gate): Phân tích chất lượng ảnh. Nếu ảnh mờ/thiếu sáng, trả về lỗi ngay (để tiết kiệm tiền gọi API chấm điểm).

Phase 02 (Stabilization): Dùng kỹ thuật Prompt Chaining để trích xuất dữ liệu thô.

Phase 03 (Judgement V12): Chấm điểm dựa trên Rubric sư phạm của ông Thắng.

Phase 04 (Self-Verification - MỚI): Một Agent AI thứ hai (Judge-Agent) sẽ kiểm tra lại kết quả của Phase 03.

Confidence Score: Nếu độ tự tin < 0.7 hoặc có sự mâu thuẫn giữa Phase 03 & 04 -> Hệ thống tự động gắn nhãn FLAG_FOR_HUMAN.

## III. 💸 CƠ CHẾ "COST GUARD" & QUẢN TRỊ TÀI CHÍNH
Để tránh việc ông "vỡ nợ" vì tiền API Google/Gemini khi scale lớn:

Token Estimation: Trước khi gửi bài cho AI, một module nhẹ sẽ ước tính số Token tiêu tốn.

Hard Cap per User: Quy định mỗi giáo viên chỉ được chấm tối đa X bài/ngày (theo gói dịch vụ).

Cost Logging: Mỗi bản ghi điểm số trong Database phải kèm theo trường api_cost_estimated. Cuối tháng ông sẽ biết chính xác bài nào tốn bao nhiêu tiền.

## IV. 📂 SIÊU CẤU TRÚC THƯ MỤC (PRO-LEVEL DIRECTORY)
```Plaintext
INTELGRADE_EMPIRE/
├── 📄 MASTER_BLUEPRINT_V4.md       # Hiến pháp tối cao
├── 📄 AI_GOVERNANCE_CHARTER.md     # Quy tắc đạo đức & Xử lý lỗi AI
├── 📄 docker-compose.yml           # Triệu hồi: DB, Redis, Backend, Worker, Frontend
│
├── 📂 backend/
│   ├── 📂 app/
│   │   ├── 📂 api/v1/              # Endpoints (auth.py, grading.py, stats.py)
│   │   ├── 📂 core/                # config.py (Pydantic), security.py (JWT)
│   │   ├── 📂 db/                  # session.py, migrations (Alembic)
│   │   ├── 📂 models/              # User, GradeRecord, Job, CostLog
│   │   ├── 📂 services/            
│   │   │   ├── 📄 cost_manager.py  # (MỚI) Chốt chặn ví tiền
│   │   │   ├── 📄 file_service.py  # Xử lý upload/sanitizer
│   │   │   └── 📄 grade_service.py # Logic điều phối chấm bài
│   │   └── 📂 worker/              
│   │       ├── 📄 celery_app.py    # Cấu hình Broker/Backend
│   │       └── 📄 tasks.py         # Task: task_process_grading, task_notify_telegram
│   └── 📂 tests/                   # Pytest cho API & Logic
│
├── 📂 superbrain/
│   ├── 📄 interface.py             # Cổng duy nhất vào AI
│   ├── 📂 engine_v12/              # Core logic Phase 01-03
│   ├── 📂 phase04_check/           # Logic tự soát lỗi
│   └── 📂 prompts/                 # Quản lý version: v12_prompt_final.py
│
├── 📂 frontend/                    # React (Tailwind + TanStack Query)
│   └── (Cấu trúc module hóa theo chức năng: auth, dashboard, grading)
│
└── 📂 ecosystem/
    ├── 📂 monitoring/              # Cấu hình Prometheus, Sentry (Báo lỗi về máy ông)
    └── 📂 automation/              # Make.com Blueprints, Telegram Bot code
```
## V. 📊 GOVERNANCE & METRICS (NHÓM E - GIÁM SÁT)

Nhóm E sẽ vận hành một Dashboard với các chỉ số:

Accuracy Stability: Tỷ lệ giáo viên override (sửa) điểm của AI. (Nếu > 10% -> Cần nâng cấp Prompt ngay).

Latency P90: 90% các bài tập phải được chấm xong dưới 30 giây.

Cost Efficiency: Tỷ lệ (Doanh thu/Chi phí API).

## VI. 🚀 LỘ TRÌNH THI CÔNG (DETAILED ROADMAP)

Tuần 1: The Core. Dựng Backend, DB Migration, Auth RBAC. (Nhóm A & B).

Tuần 2: The Factory. Dựng Redis, Celery và Cost Guard. Test luồng nộp bài giả lập. (Nhóm B & D).

Tuần 3: The Soul. Tích hợp Superbrain 4V10 với Phase 04. Viết Test Suite cho độ chính xác. (Nhóm C).

Tuần 4: The Interface & Monitor. Hoàn thiện Frontend, cài đặt Sentry/Grafana. (Nhóm B & E).

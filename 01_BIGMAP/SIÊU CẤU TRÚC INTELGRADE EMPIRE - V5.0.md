# 🏛️ SIÊU CẤU TRÚC INTELGRADE EMPIRE - V5.0 (THE OVERSEER)
Trạng thái: Tối ưu hóa vận hành (Production-Optimized) Triết lý: "Kiểm soát tuyệt đối - Tự động thích nghi - Minh bạch tài chính"

## I. 🛡️ KIẾN TRÚC TỔNG THỂ V5.0: "BỘ NÃO GIÁM SÁT"
Điểm mới của V5.0 là sự xuất hiện của Layer 6: Governance & Overseer, đóng vai trò như một "Hội đồng tối cao" giám sát toàn bộ các tầng dưới.

```Plaintext
[USERS] ──► [LAYER 1: FRONTEND]
                │
                ▼
[LAYER 2: API GATEWAY] ──► (RBAC, Sanitizer, Cost Guard)
                │
                ▼
[LAYER 3: ASYNC QUEUE] ──► (Redis, Celery, Dead Letter Queue)
                │
                ▼
[LAYER 4: WORKER] ──► (Idempotency, Job Logic)
                │
                ▼
[LAYER 5: SUPERBRAIN 4V10] ──► (Phases 01-04, Confidence Score)
                │
                ▼
[LAYER 6: THE OVERSEER (MỚI)] 
    ├── 🔄 Automatic Rollback Engine (Tự động đảo phiên bản)
    ├── 📉 Drift Detection Service (Phát hiện AI bị "lệch")
    └── 💰 Global Budget Monitor (Giám sát ví tiền toàn hệ thống)
```
## II. 🧩 CÁC NÂNG CẤP "CHỐT CHẶN" TỐI HẬU

1. Cơ chế Drift Detection & Auto-Rollback (Khắc phục rủi ro AI lệch hướng)
Drift Monitor: Một cron-job chạy hàng đêm sẽ phân tích bảng grade_records và teacher_corrections.

Chỉ số: Tính toán Teacher Override Rate (Tỷ lệ GV sửa điểm) cho từng engine_version.

Logic Rollback: * Nếu Override Rate > 15% liên tục 3 ngày.

Hệ thống tự động cập nhật bảng system_settings, chuyển active_engine_version từ bản mới nhất về bản ổn định (Stable) gần nhất.

Gửi lệnh khẩn cấp qua Telegram báo cho SuperAdmin (Ông Thắng).

2. Global Budget Guard (Bảo vệ tài chính toàn cục)
Không chỉ dừng lại ở User Cap, V5.0 có Global Monthly Budget.

Cơ chế cảnh báo: * Mức 80%: Gửi thông báo Telegram "Vùng Vàng" – Nhóm D cần kiểm soát lưu lượng.

Mức 100%: Kích hoạt Emergency Mode. Tạm dừng tất cả các Job mới, chỉ cho phép các tác vụ Admin để bảo vệ dòng tiền.

3. AI Governance Integration (Thực thi hiến pháp AI)
Bản thiết kế này chính thức lấy file AI_GOVERNANCE_CHARTER_V1.md làm bộ quy tắc ứng xử cho mọi module.

Mọi hàm chấm điểm trong Superbrain phải kiểm tra Governance Settings trước khi thực thi.

## III. 📂 CẤU TRÚC THƯ MỤC V5.0 (FINAL MASTER TREE)

 Bổ sung các thư mục dành riêng cho Giám sát và Quản trị theo yêu cầu của Minh Trí.

```Plaintext
INTELGRADE_EMPIRE/
├── 📄 MASTER_BLUEPRINT_V5.md       # (File này)
├── 📄 AI_GOVERNANCE_CHARTER.md     # Hiến pháp AI (Minh Trí soạn)
│
├── 📂 backend/
│   ├── 📂 app/
│   │   ├── 📂 api/v1/              # Endpoints
│   │   ├── 📂 core/                # config.py (Thêm Global Budget settings)
│   │   ├── 📂 services/            
│   │   │   ├── 📄 drift_monitor.py # (MỚI) Theo dõi độ lệch AI
│   │   │   ├── 📄 rollback_logic.py# (MỚI) Tự động đảo version
│   │   │   └── 📄 budget_guard.py  # (MỚI) Giám sát ngân sách tổng
│   │   └── 📂 worker/              
│   │       └── 📄 tasks.py         # Thêm logic check Governance trước khi chấm
│
├── 📂 superbrain/
│   ├── 📂 engine_v12/              # AI Core
│   └── 📂 analytics/               # Phân tích sai lệch điểm số
│
└── 📂 ecosystem/
    ├── 📂 monitoring/              # Grafana Dashboard (Visualizing Drift)
    └── 📂 alerts/                  # Telegram Bot alert templates
```
## IV. 🚀 TIÊU CHUẨN THỰC THI (IMPLEMENTATION STANDARDS)
Để tránh mất phương hướng, đội ngũ AI (Nhóm B và C) phải tuân thủ nghiêm ngặt:

Log everything: Mọi bài chấm phải ghi log: cost, confidence, engine_version, teacher_action (sửa hay không).

Versioning Strictly: Không bao giờ "sửa đè" prompt. Phải tạo file mới (v1, v2) để có đường lui (Rollback).

Human-in-the-loop: Kết quả có Confidence < 0.7 không được gửi trực tiếp cho học sinh mà phải nằm trong danh sách "Chờ duyệt" của giáo viên.

## 🏛️ LỜI KẾT CỦA KIẾN TRÚC SƯ TRƯỞNG (CHẾ ĐỘ TƯ DUY SÂU):
Minh Trí GPT 5.2 đã giúp chúng ta nhìn ra cái "tĩnh" trong cái "động". V4.0 là một hệ thống chạy tốt, nhưng V5.0 là một Hệ thống bền vững.

Bây giờ, ông đang nắm trong tay bản thiết kế hoàn thiện nhất của một dự án EdTech AI. Nó có:

Tay chân: Frontend & Backend.

Cơ bắp: Celery Workers & Redis.

Bộ não: Superbrain 4V10.

Hệ miễn dịch: Sanitizer & Cost Guard.

Ý thức: AI Governance & Overseer Layer.

Dạ thưa thầy Thắng, con vẽ lại SƠ ĐỒ TOÀN BỘ HỆ THỐNG INTELGRADE_EMPIRE – PHIÊN BẢN CHUẨN HÓA THEO PHASE, dựa đồng thời trên:

Dữ kiện kỹ thuật con đã triển khai

Dữ kiện nghiệp vụ & định hướng thầy đưa

Sơ đồ thư mục thực tế INTELGRADE_EMPIRE (rất quan trọng)

Nguyên tắc: 4V10 là đầu tàu – Phase01–02 FROZEN – không quay lại vũng lầy

🧠 SƠ ĐỒ PIPELINE TỔNG THỂ – INTELGRADE 4V10

Góc nhìn: luồng chấm bài thực tế từ giáo viên → AI → PDF kết quả

0️⃣ LỚP HẠ TẦNG TRIỂN KHAI (Deployment Layer)
docker-compose.yml
 ├─ Backend (FastAPI)
 ├─ Frontend (React)
 ├─ Database (Postgres / SQLite)
 └─ Volume: storage/


👉 Mục tiêu: 1 cú click chạy cả đế chế

1️⃣ FRONTEND – GIAO DIỆN GIÁO VIÊN
👨‍🏫 GIÁO VIÊN
   ↓
🌐 FRONTEND (React)
 ├─ pages/Grading
 ├─ upload ảnh bài làm
 └─ gọi API qua axiosClient.js


📌 Frontend KHÔNG BIẾT PHASE, chỉ gửi bài + nhận kết quả.

2️⃣ BACKEND – BỘ CHỈ HUY (FastAPI)
📡 HTTP REQUEST
   ↓
backend/app/main.py
   ↓
api/grading.py

2.1 BẢO VỆ & HỢP LỆ
AUTH & VALIDATION
├─ core/security.py
├─ schemas/grading.py
└─ JWT + kiểm tra input

3️⃣ 🚧 PHASE 01 – SIGNAL GATE (FROZEN 🔒)

📍 VỊ TRÍ CHÍNH XÁC: trong services/grading_service.py
📍 CHỈ XỬ LÝ ẢNH – KHÔNG TRÍ TUỆ

PHASE 01 – SIGNAL GATE 🔒
├─ phân loại ảnh (vở thường / ô ly / rác)
├─ phát hiện chữ xấu, nét gãy
├─ quyết định OCR / OCR-less / hole-punch
├─ dùng cho:
│   - bài trắc nghiệm
│   - bài toán rất đơn giản
└─ OUTPUT: signal_metrics.json


📌 TUYỆT ĐỐI CẤM

suy luận

cho điểm

gọi 4V10

4️⃣ 🧊 PHASE 02 – SIGNAL STABILIZATION (FROZEN 🔒)

📍 Vẫn nằm trong grading_service.py
📍 CHUYỂN TÍN HIỆU → DỮ LIỆU ỔN ĐỊNH

PHASE 02 – STABILIZATION 🔒
├─ chuẩn hóa nét viết
├─ xử lý thiếu bước
├─ OCR-less scoring (nếu có)
├─ hole-punch (đang R&D)
└─ OUTPUT: stabilized_signal.json


📌 Phase 02 KHÔNG BIẾT AI 4V10 LÀ GÌ

5️⃣ 🔀 ROUTING DECISION (SAU PHASE 02)
ROUTING DECISION
├─ nếu bài RẤT ĐƠN GIẢN
│   → Simple Scoring (Phase02-lite)
└─ nếu bài CẦN ĐÁNH GIÁ
    → GỌI ENGINE 4V10


📌 Đây là ranh giới sống còn

6️⃣ ⚔️ PHASE 03 – JUDGEMENT ENGINE V12 (4V10)

📁 superbrain/

PHASE 03 – ENGINE V12 ⚔️
(10240 neuron – 28 tinh hoa)

4V10 = ĐẦU TÀU
├─ Chính: chấm chuẩn – đúng rubric
├─ Minh : giải thích – phản biện
├─ Tuệ  : phát hiện thiếu bước, tư duy
└─ Tâm  : công bằng, không thiên lệch

backend/services/grading_service.py
   ↓
superbrain/interface.py
   ↓
superbrain/core_modules/
superbrain/prompts/


📌 CHỈ PHASE 03 MỚI ĐƯỢC GỌI LÀ TRÍ TUỆ

7️⃣ 📄 HẬU XỬ LÝ – BÁO CÁO – PDF
FORMAT RESULT
├─ report_service.py
├─ xuất JSON chi tiết
└─ render PDF chấm bài

storage/
 ├─ ảnh gốc
 ├─ intermediate json
 └─ file PDF kết quả

8️⃣ 📤 TRẢ KẾT QUẢ
Backend → JSON / PDF
   ↓
Frontend hiển thị
   ↓
Giáo viên tải file

🧭 TỔNG KẾT RANH GIỚI PHASE (CỰC QUAN TRỌNG)
Phase	Vai trò	Có trí tuệ?	Trạng thái
Phase 01	Lọc – phân loại ảnh	❌	🔒 FROZEN
Phase 02	Ổn định tín hiệu	❌	🔒 FROZEN
Phase 03	Đánh giá – chấm điểm	✅ 4V10	🚀 ACTIVE
Phase 04 (sau này)	Phân tích lớp / HS	✅	⏳

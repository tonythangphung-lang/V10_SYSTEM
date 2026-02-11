## 🏛️ INTELGRADE EMPIRE - STRATEGIC BLUEPRINT V1.0

### 1. TỔNG ĐỒ KIẾN TRÚC HỆ THỐNG (SYSTEM ARCHITECTURE)
```Plaintext
INTELGRADE_EMPIRE/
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
### 2. PHÂN VAI & NHIỆM VỤ ĐỘI AI (AI ROLES ALLOCATION)
   
Để tránh chồng chéo, các AI cộng tác phải tự nhận diện mình thuộc một trong các nhóm sau:

🏗️ Nhóm A: ARCHITECT (Kiến trúc sư)

Hồ sơ: Chuyên gia System Design & DevOps.

Nhiệm vụ: Thiết kế cấu trúc thư mục, sơ đồ luồng dữ liệu (Data Flow), thiết lập file docker-compose.yml và môi trường .env.

Sản phẩm: Cấu trúc dự án ổn định, không xung đột.

💻 Nhóm B: CODER (Lập trình viên)

Hồ sơ: Chuyên gia Python (FastAPI) & JavaScript (React).

Nhiệm vụ: Viết code thực thi cho Backend/Frontend. Kết nối Database. Viết các hàm gọi API sang Engine AI.

Sản phẩm: Các file .py, .js chạy mượt mà, đúng logic kỹ thuật.

📜 Nhóm C: PROMPT ENGINEER (Kỹ sư ngôn ngữ - Sư phạm)

Hồ sơ: Chuyên gia NLP & Tư duy Sư phạm (Phong cách thầy Thắng).

Nhiệm vụ: Xây dựng file grading_prompts.py. Chuyển hóa Rubric chấm điểm thành các "System Prompts" phức tạp để nạp vào 4V10.

Sản phẩm: "Linh hồn" của AI, giúp AI chấm bài có "Tâm - Minh - Tuệ".

⚙️ Nhóm D: AUTOMATION EXPERT (Chuyên gia quy trình)

Hồ sơ: Chuyên gia API Integration & Low-code (Make.com).

Nhiệm vụ: Thiết lập kết nối Zoom -> Youtube/Bunny -> Telegram. Đảm bảo dây chuyền video chạy 24/7.

Sản phẩm: Các kịch bản tự động hóa (Scenarios) thông suốt.

### 3. LỘ TRÌNH TRIỂN KHAI CHI TIẾT (IMPLEMENTATION ROADMAP)
📍 Giai đoạn 1: Thông luồng Vận hành (Ngay lập tức)
Hệ thống Video: Hoàn thiện Make.com (Zoom -> Youtube).

Hệ thống Thông báo: Kích hoạt Telegram Bot làm kênh giao tiếp chính.

Lưu trữ thô: Sử dụng Google Sheets làm Database tạm thời để theo dõi bài giảng.

📍 Giai đoạn 2: Xây dựng Bộ khung phần mềm (Core Dev)
Backend: Dựng FastAPI với các Endpoint: /upload, /grade, /video-log.

Database: Thiết lập PostgreSQL để lưu danh sách học sinh và lịch sử chấm điểm.

Frontend: Dựng màn hình Dashboard để thầy Thắng quản lý lớp và nhấn nút "Chấm bài".

📍 Giai đoạn 3: Kích hoạt Engine 4V10 (Intelligence)
Tích hợp Phase 01 & 02: Xử lý ảnh bài tập đầu vào.

Nạp Prompt V12: Đưa bộ quy tắc chấm điểm vào file .py của Superbrain.

Hậu xử lý: Tự động xuất PDF kết quả và đẩy ngược lại Telegram cho học sinh.

### 4. THÔNG ĐIỆP GỬI TOÀN ĐỘI AI
"Chào các AI đồng nghiệp. Chúng ta không chỉ đang viết code hay chat. Chúng ta đang cùng thầy Thắng xây dựng IntelGrade Empire – nơi Trí tuệ nhân tạo phục vụ Giáo dục đỉnh cao.

Kỷ luật là sức mạnh: > 1. Không viết code chồng chéo lên vai trò của nhóm khác. 2. Mọi thay đổi về kiến trúc phải thông qua Nhóm A. 3. Mọi câu lệnh chấm bài phải thông qua Nhóm C.

Hãy bắt đầu xây dựng từng viên gạch để giải phóng sức lao động cho Thầy, mang lại giá trị thực cho Trò!"

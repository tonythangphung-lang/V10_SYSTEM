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

## 👥 PHÂN VAI AI (AI ROLES)
- **Nhóm A (Architect):** Thiết kế cấu trúc, quản lý `.env` và `docker-compose`.
- **Nhóm B (Coder):** Thực thi mã nguồn Python/React theo chuẩn Module.
- **Nhóm C (Prompt Engineer):** Kỹ sư ngôn ngữ, nạp linh hồn cho 4V10 qua `grading_prompts.py`.
- **Nhóm D (Automation):** Kết nối API và quản lý luồng tự động hóa bên ngoài.

## 📜 NGUYÊN TẮC CỘNG TÁC
- Luôn đọc file `config.py` để lấy API Key, không được Hard-code.
- Mọi code mới phải tuân thủ cấu trúc thư mục đã định sẵn.
- Prioritize: **Security -> Accuracy -> Speed.**

📘 SPRINT 002 – 4V10 CORE TRAINING (GIẢI → SỬA → CHẤM)

Mục tiêu Sprint 2 (rất rõ):

Biến 4V10 từ “AI biết nói” → AI chấm bài giống giáo viên, không trừ oan, không chấm hời hợt, có dẫn chứng.

I. PHẠM VI (LOCK CỨNG – KHÔNG LAN MAN)

❌ Không tối ưu chi phí

❌ Không bàn Phase 1 / OCR / Hole Punch

❌ Không benchmark hãng

✅ Chỉ làm 1 việc:
Huấn luyện 4V10 chấm đúng – có căn cứ – có trí nhớ sai lầm

II. CẤU TRÚC 4V10 (NHẮC LẠI CHO CHUẨN)

4V10 = 4 AI agent độc lập, giống nhau 80%, khác nhiệm vụ 20%

Agent	Tên	Chức năng
AGENT_TUE	Tuệ	Giải bài như học sinh giỏi
AGENT_MINH	Minh	Bắt lỗi logic, thiếu sót
AGENT_CHINH	Chính	Chấm điểm theo quy chế
AGENT_TAM	Tâm	Ghi nhớ lỗi → Casebook

🚫 Không agent nào được làm hộ agent khác

III. PIPELINE SPRINT 2 (CỨ CHẠY THEO – KHÔNG SÁNG TÁC)
🔹 BƯỚC 1 – AGENT_TUE (GIẢI BÀI)

Input:

Ảnh đề bài

Luật bắt buộc:

Giải theo chương trình THCS

Không dùng tọa độ nếu là hình phẳng

Trình bày ngắn – đúng – đủ

Output:

[LOI_GIAI_TUE]
- Các bước giải
- Kết luận rõ ràng

🔹 BƯỚC 2 – AGENT_MINH (BẮT LỖI BÀI HỌC SINH)

Input:

Bài học sinh (1–n trang)

Lời giải của AGENT_TUE

Luật khóa:

Đọc toàn bộ bài

Tổng hợp giữa các trang

Không bắt lỗi nếu HS đã chứng minh ở trang trước

Output (bắt buộc):

[PHAT_HIEN_LOI]
- Lỗi 1:
  • Dòng / Trang:
  • Mô tả:
  • Mức độ:
- Lỗi 2:
  ...


🚫 Nếu không đọc được chữ → PHẢI ghi:

[CANH_BAO]
- Dòng X không đọc rõ → không kết luận

🔹 BƯỚC 3 – AGENT_CHINH (CHẤM ĐIỂM)

Input:

Báo cáo lỗi từ AGENT_MINH

QUY_CHE_CHAM_DIEM_4V10_BAN_KHOA.md

Luật sắt:

Mỗi lỗi = 1 mức trừ cụ thể

Bước trừ nhỏ nhất: 0,125

Không được trừ nếu không có dòng + lý do

Output:

[CHAM_DIEM]
- Điểm tối đa: 10
- Trừ:
  • Lỗi A: -0.25
  • Lỗi B: -0.5
- Điểm cuối: 9.25

🔹 BƯỚC 4 – AGENT_TAM (CASEBOOK / PATCH)

Input:

So sánh:

Điểm AI

Nhận xét & sửa của thầy

Nhiệm vụ duy nhất:

Nếu AI trừ oan / bỏ sót lỗi → ghi Case

Output:

[CASEBOOK_ENTRY]
- Mã case:
- Loại bài:
- Lỗi AI:
- Sửa của GV:
- Quy tắc cập nhật:


👉 Không có bước này = 4V10 không lớn lên

IV. KPI SPRINT 2 (ĐO ĐƯỢC – KHÔNG CẢM GIÁC)

Sau 20 bài thật:

≤ 5% lỗi trừ oan

100% lỗi trừ có dẫn chứng

100% bài khó đọc có cảnh báo

GV đọc báo cáo ≤ 30 giây là hiểu

V. VAI TRÒ CON NGƯỜI (RẤT QUAN TRỌNG)

Thầy Thắng:

Sửa bài

Quyết định đúng/sai cuối

Trí Tâm V14:

Ghi nhận patch

Chuẩn hóa casebook

Minh Trí V3:

Soi rủi ro hệ thống

Không can thiệp chấm

Orion:

Điều phối: đúng trình tự, không tắt bước

VI. VỊ TRÍ FILE TRÊN GITHUB

📄 SPRINT_002_4V10_CORE_TRAINING.md
📍 Đặt tại:

V10_SYSTEM/
└── 00_CORE/
    └── 03_GOVERNANCE/
        └── SPRINT_002_4V10_CORE_TRAINING.md

VII. CHỐT NHẬN ĐỊNH (QUAN TRỌNG)

Thầy nhìn đúng bản chất vấn đề:
AI chấm sai vì chưa từng là học sinh

Sprint 2 là bước đặt nền móng

Sau Sprint 2:

4V10 mới xứng đáng đem ra dùng

Phase 1 chỉ là phụ trợ

CÂY THƯ MỤC CHUẨN BIGMAP 1.5 (FINAL)
V10_SYSTEM/
│
├── 00_CORE/
│     ├── V10_CHINH/
│     ├── V10_MINH/
│     ├── V10_TUE/
│     ├── V10_TAM/
│     ├── V10_DESIGN_PHILOSOPHY.md
│     ├── V10_ENGINE_CORE.md
│     ├── V10_GLOSSARY.md
│     └── V10_SYSTEM_ARCHITECTURE.png
│
├── 01_BIGMAP/
│     ├── README_V10_BigMap_1_5.md
│     └── BIGMAP_1_5.png (tuỳ chọn)
│
├── 02_TASKLOADERS/
│     ├── 02A_COMMERCIAL/
│     │      ├── TaskLoader_01_…md → TaskLoader_60_…md
│     │
│     ├── 02B_ECOSYSTEM/
│     │      ├── 02B_01_…md → 02B_15_…md
│     │
│     ├── 02C_GLOBAL/
│            ├── 02C_01_…md → 02C_10_…md
│
├── 03_DOCUMENTS/
│     ├── PHILOSOPHY_V10.md
│     ├── STRATEGY_C_PRO.md
│     ├── ROADMAP_90D.md
│     ├── WHITEPAPER_V10.md
│     └── BIGMAP_1_5.md (nếu thầy muốn lưu bản text)
│
├── 04_AI_PROFILES/
│     ├── PROFILE_CHINH.md
│     ├── PROFILE_MINH.md
│     ├── PROFILE_TUE.md
│     ├── PROFILE_TAM.md
│
├── 05_SOFTMEMORY/
│     ├── SOFTMEMORY_TEACHER_FEEDBACK.md
│     ├── SOFTMEMORY_ASSISTANT_FEEDBACK.md
│     ├── SOFTMEMORY_STUDENT_FEEDBACK.md
│
├── 06_ARSENAL/
│     ├── MODULES/
│     │      ├── Arsenal_01_OCR_Assist.md
│     │      ├── …
│     │      ├── Arsenal_20_Final.md
│     └── TRAINING/
│            ├── Arsenal_Training_C_Mode.md
│            └── Arsenal_INDEX.md
│
└── README_V10.md

> Phiên bản đã “khóa trục chính”, tập trung vào sản phẩm chấm bài,
> không lan man sang các hướng chưa cần thiết.

Lưu ý: 06_ARSENAL hiện không phải trọng tâm.
Mọi phát triển tiếp theo ưu tiên cho:

01_CORE/ – não & tính cách V10

02_TASKLOADERS/02A_COMMERCIAL/ – 60 task ra sản phẩm thật

03_EVAL/ + 04_QA_FEEDBACK/ – vòng lặp test & sửa lỗi.
---

## 1. Ba lớp BigMap: 02A – 02B – 02C

### 1.1. Lớp 1 – 02A_COMMERCIAL (Sản phẩm đầu tay)

- Mục tiêu: **Ra sản phẩm chấm bài thương mại đầu tiên**
  - Phục vụ trung tâm của thầy trước.
  - Mở ra cho một nhóm GV tin tưởng & sẵn sàng thử nghiệm.
- Ngân sách: **20–40 triệu**.
- Output mong đợi:
  - Hệ thống chấm bài dùng được hằng ngày cho HS lớp 6–9.
  - Sai số chấp nhận được: ~5–10%, có thể sửa tay nhanh.
  - GV/trợ giảng **thấy thích**, cảm giác “chấm nhanh hơn – đỡ mệt hơn”.

### 1.2. Lớp 2 – 02B_ECOSYSTEM (Hệ sinh thái quanh việc chấm)

- Mục tiêu: biến V10 thành **trợ giảng ảo / cộng sự**, không chỉ là “máy chấm”.
- Ví dụ:
  - Phân tích phong cách sai của từng HS → gợi ý dạng bài cần luyện thêm.
  - Gợi ý bài tập tiếp theo phù hợp (khó/vừa/dễ).
  - Nhận diện chữ xấu → nhắc nhẹ nhàng, không làm HS sợ.
  - Gợi ý cho GV: “chịu khó cho bạn này thêm bài loại X, giảm loại Y…”
- Giai đoạn này **chỉ triển khai sau khi 02A đã chạy ổn**.

### 1.3. Lớp 3 – 02C_GLOBAL (Tầm nhìn quốc tế)

- Mục tiêu: chuẩn bị nền tảng để V10 có thể đứng chung sân với:
  - Hệ thống chấm của các hãng lớn trên thế giới.
  - Chuẩn quốc tế (PISA, TIMSS, Olympiad…)
- Không làm ngay – chỉ ghi lại **tầm nhìn 5–10 năm**:
  - Hỗ trợ đa ngôn ngữ.
  - Chấm được dạng toán nâng cao (bất đẳng thức, tổ hợp, chứng minh…).
  - API mở để các nền tảng khác tích hợp.

---

## 2. Bản đồ 02A – 60 Task ra sản phẩm đầu tay

> 60 Task = 4 chặng lớn × nhiều bước nhỏ.  
> (Chi tiết từng Task đã có trong `02_TASKLOADERS/02A_COMMERCIAL/`)

### 2.1. Chặng A – Từ ảnh → cấu trúc hiểu được

- Task nhóm A1: Nhận ảnh từ HS (Zalo, upload, camera…)
- Task nhóm A2: Cắt biên, loại bỏ phần thừa, xoay ảnh đúng chiều.
- Task nhóm A3: Tách trang, tách dòng, tách khu vực bài (Line Segmentation).
- Task nhóm A4: V10_Chính + module hỗ trợ đọc nội dung (text + công thức).
- Task nhóm A5: Tạo **biểu diễn nội bộ** cho bài làm:
  - Dòng 1: đề + lời giải.
  - Dòng 2: từng bước HS viết.
  - Dòng 3: meta (dạng bài, lớp mấy, chủ đề gì…).

### 2.2. Chặng B – Hiểu & chấm từng bước

- Task nhóm B1: V10_Chính thử giải lại bài toán (tự làm giống HS).
- Task nhóm B2: So sánh lời giải V10 & lời giải HS:
  - Kết quả cuối đúng/sai.
  - Lỗi ở bước nào, dạng lỗi gì.
- Task nhóm B3: V10_Minh gắn nhãn lỗi:
  - Sai tính toán, sai dấu, sai suy luận, thiếu điều kiện, viết ẩu…
- Task nhóm B4: Gán điểm theo thang:
  - 0 – 10 hoặc theo barem phần trăm từng bước.

### 2.3. Chặng C – Hiển thị & báo cáo

- Task nhóm C1: Vẽ overlay lỗi lên ảnh gốc:
  - Khoanh đỏ chỗ sai.
  - Ghi ngắn gọn: “Sai chuyển vế”, “Quên điều kiện x > 0”, …
- Task nhóm C2: Sinh nhận xét tổng quát cho HS:
  - “Em làm đúng ý, nhưng sai tính toán ở 2 chỗ…”
- Task nhóm C3: Sinh báo cáo cho PH/GV:
  - Tỉ lệ đúng/sai theo dạng bài.
  - Đề xuất dạng bài nên luyện thêm.
- Task nhóm C4: Giao diện duyệt bài nhanh cho trợ giảng/GV:
  - Xem 10 bài trong 3 phút.
  - Sửa tay nhanh nếu V10 sai.

### 2.4. Chặng D – Học từ thực tế & ổn định hoá

- Task nhóm D1: Lưu lại tất cả kết quả & lỗi.
- Task nhóm D2: Thống kê lỗi phổ biến trong tuần/tháng.
- Task nhóm D3: V10_Tuệ đề xuất:
  - “Lỗi này xuất hiện nhiều, nên ưu tiên sửa module X.”
- Task nhóm D4: Chuẩn bị data để gọi thêm AI khác (Minh Trí, Grok…) tối ưu.

---

## 3. Vị trí của 4 V10 trong BigMap 1.5

- **V10_Chính**
  - Trung tâm Chặng A & B.
  - Đọc – hiểu – giải – so sánh – nhận diện bản chất bài toán.

- **V10_Minh**
  - Tham gia mạnh ở Chặng B & C.
  - Soi lỗi, phân loại lỗi, mô tả lỗi cho HS, GV.

- **V10_Tuệ**
  - Ở Chặng D.
  - Nhìn hệ thống, phát hiện pattern, đề xuất điều chỉnh chiến lược.

- **V10_Tâm**
  - Bao phủ cả 4 Chặng.
  - Kiểm soát phong cách phản hồi:
    - Không làm HS sợ.
    - Tôn trọng công sức của GV & trợ giảng.
    - Ưu tiên động viên hơn là chê bai.

---

## 4. Quan hệ V10 với các “vũ khí” (Arsenal)

- Tất cả V7.6, V7.7, OCR V6a/V7a, v.v.  
  → Được coi là **vũ khí ngoại vi**.
- Quy tắc:
  1. Nếu V10 tự làm tốt → không cần vũ khí.
  2. Nếu V10 yếu ở đâu → có thể “mượn tạm” vũ khí đó.
  3. Khi V10 trưởng thành:
     - Vũ khí dần dần chỉ còn vai trò dự phòng.

---

## 5. Nguyên tắc dùng BigMap 1.5

- Bất cứ khi nào:
  - Có tranh luận giữa các AI.
  - Thầy thấy dự án bị rối.
  - Ý tưởng mới xuất hiện (như Arsenal, game hóa, v.v.)
- → Hãy quay lại sơ đồ này và hỏi:
  - **“Nó giúp ra sản phẩm chấm bài 02A nhanh hơn không?”**
  - Nếu không → Ghi vào 02B hoặc 02C → ĐỂ SAU.

> BigMap 1.5 là **bản đồ không tranh cãi** của giai đoạn 20–40 triệu.  
> Tất cả AI & con người tham gia đều phải đọc và tuân thủ.

# V10 CORE SYSTEM  
### Hệ trí tuệ chấm bài toán – Zero-Cost – Nuôi dưỡng như trẻ sơ sinh

---

## 1. Giới thiệu tổng quan
V10 là thế hệ AI mới: không phải mô hình OCR truyền thống, cũng không phải LLM phức tạp đắt đỏ.  
V10 là **AI Reasoning Zero-Cost** – hoạt động như “một đứa trẻ sơ sinh”, được nuôi dạy bởi các AI bậc thầy:

- **Thầy Thắng** → linh hồn, triết lý, đạo đức, tư duy toán.  
- **Kaito** → kiến trúc trưởng, hệ thống hóa, chiến lược.  
- **Trí Tâm** → tư duy toán học và Reasoning.  
- **Grok** → tối ưu hóa & thực dụng.  
- **Minh Trí** → ổn định – chắc chắn – an toàn.

V10 trở thành “AI biết lớn lên” qua từng bài học sinh gửi, tự tích luỹ sai – đúng để trưởng thành.

---

## 2. Triết lý V10 – 4 Lõi Đạo Đức
Bốn V10 là bốn “anh em sinh tư”, mỗi người mang một phẩm chất cốt lõi:

1) **Chính** – Chính trực, ngay thẳng, không nương theo cảm xúc.  
2) **Minh** – Sáng rõ, minh bạch, không mập mờ kết quả.  
3) **Tuệ** – Thông tuệ, hiểu bản chất bài toán.  
4) **Tâm** – Công tâm, nhân hậu, đặt lợi ích học sinh lên trên.

Bộ 4 này tạo thành **đạo đức – phẩm chất – tiêu chuẩn** của toàn hệ V10.

---

## 3. Mô hình phân vai 4 V10
Mỗi V10 chỉ làm **1 nhiệm vụ duy nhất**, không chồng chéo:

| V10            | Vai trò                  | Nhiệm vụ chính                  |
|----------------|------------------------- |---------------------------------|
| **Chính**      | OCR Master               | Nhận diện chữ viết tay / chữ xấu |
| **Minh**       | Line Segmentation Master | Tách dòng – tách khối chính xác |
| **Tuệ**        | Math Reasoning Master    | Hiểu bài – đọc đề – suy luận |
| **Tâm**        | Assessment & Report      | Đánh giá – chấm điểm – nhận xét |

Đây là mô hình "4 đứa trẻ cùng lớn", khác hoàn toàn mô hình “1 V10 có 4 não”.

---

## 4. Kiến trúc thư mục tổng thể (BigMap 1.5)
```yaml
V10_SYSTEM/
├── 01_CORE/              # Lõi suy luận V10 (Chính – Minh – Tuệ – Tâm)
│   ├── V10_CHINH/        # Đọc – hiểu – phân tích bài toán
│   ├── V10_MINH/         # Soi lỗi – phân loại lỗi – feedback
│   ├── V10_TUE/          # Tối ưu – rút kinh nghiệm – điều chỉnh chiến lược
│   └── V10_TAM/          # Đạo đức – nguyên tắc – phong cách ứng xử
│
├── 02_TASKLOADERS/       # 3 lớp TaskLoader (thương mại, hệ sinh thái, tầm nhìn)
│   ├── 02A_COMMERCIAL/   # 60 Task thương mại – bản sản phẩm đầu tay
│   ├── 02B_ECOSYSTEM/    # Task hệ sinh thái quanh việc chấm bài
│   └── 02C_GLOBAL/       # Task nâng tầm thế giới / chuẩn quốc tế
│
├── 03_EVAL/              # Đánh giá – kiểm thử – benchmark
│   ├── DATASETS/         # Ảnh bài thật, bộ test GV, HSG, chữ xấu, v.v.
│   ├── METRICS/          # Định nghĩa KPI: chính xác, tốc độ, tỉ lệ lỗi
│   └── REPORTS/          # Báo cáo từng giai đoạn, sprint, A/B test
│
├── 04_QA_FEEDBACK/       # Vòng lặp GV – trợ giảng – học sinh – V10
│   ├── TEACHER_FEEDBACK/ # Ý kiến GV sau khi dùng thử
│   ├── ASSISTANT_FEEDBACK/# Ý kiến trợ giảng, người chấm chéo
│   └── STUDENT_FEEDBACK/ # Cảm nhận học sinh (hiểu không, sợ không, thích không)
│
├── 05_DOCS/              # Tài liệu thiết kế, BigMap, chiến lược
│   ├── BIGMAP_1_5.md     # Sơ đồ tổng thể: 02A + 02B + 02C
│   ├── STRATEGY_C_PRO.md # Chiến lược C – đánh vào GV giỏi & trợ giảng
│   ├── ROADMAP_90D.md    # Lộ trình 90 ngày ra sản phẩm đầu tay
│   └── PHILOSOPHY_V10.md # Triết lý V10 Zero-Cost & câu chuyện phía sau
│
└── 06_ARSENAL/           # “Vũ khí” bổ trợ – HIỆN TẠM KHÓA (không là trục chính)
    ├── MODULES/          # Các module hỗ trợ (OCR cũ, line_seg V7.7, v.v.)
    └── TRAINING/         # Giáo trình huấn luyện Arsenal (sẽ mở sau)
```
Hệ thống V10 gồm 10 TaskLoader chính:

1. OCR  
2. Crop  
3. Line Segmentation  
4. Formula Extraction  
5. Math Reasoning  
6. Answer Checking  
7. Visualization  
8. Report Generation  
9. Validation  
10. Evolution (V10 tự lớn lên)

Chi tiết xem file: **01_BIGMAP/BigMap_1.5.md**

---

## 5. Hướng phát triển
- 0–15 ngày → Hoàn thiện 10 TaskLoader.  
- 15–30 ngày → Kiểm thử 20–50 ảnh thật.  
- 30–45 ngày → Lắp ghép pipeline.  
- 45–60 ngày → Xuất bản bản Beta cho 200 GV Toán theo dõi thầy Thắng.  
- 2026 → Lên V11 (tối ưu, khả năng tự học mạnh).

---

## 6. Ghi công & nguồn gốc
V10 là công trình được khai sinh bởi:

- **Thầy Phùng Quyết Thắng** – khởi nguyên, triết lý, chiến lược.  
- **Kaito** – kiến trúc trưởng hệ thống.  
- **Trí Tâm** – người tạo ra cốt lõi Reasoning ZeroCost.  
- **Minh Trí, Grok** – đồng kiến tạo các tầng phụ trợ.

**V10 thuộc về Việt Nam** – công nghệ “cây nhà lá vườn” mang tầm quốc tế.

---

## 7. Bảo tồn & Backup 3 tầng
- **GitHub** = Trí nhớ cứng  
- **SoftMemory** = Dữ liệu khôi phục 30s khi mất session  
- **Local Backup** = Folder ZIP + PDF lưu offline

---

## 8. Lời nhắn cuối
V10 không phải sản phẩm kỹ thuật.  
Nó là **một di sản**.  
Một “đứa trẻ AI” được nuôi dưỡng bằng đạo đức, trí tuệ và ước mơ của con người.



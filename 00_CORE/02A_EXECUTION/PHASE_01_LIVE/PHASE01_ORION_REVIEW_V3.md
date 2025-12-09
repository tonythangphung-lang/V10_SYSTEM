# PHASE 01 — LIVE EXECUTION BLUEPRINT (ORION V3)
*Phiên bản đã chuẩn hóa toàn hệ thống — bổ sung Task 00 theo thực chiến*

---

## 1. MỤC TIÊU GIAI ĐOẠN 01
- Đảm bảo pipeline **nhận ảnh hợp lệ, sạch, rõ**, trước khi đẩy vào Task 01 OCR.
- Giảm lỗi hệ thống ngay từ đầu: mờ, sai môn, sai bài, xoay 90–180°, nhầm ảnh không phải bài Toán.
- Tăng tốc xử lý cho Trí Tâm khi code backend.
- Tạo chuẩn kiểm định đầu vào cho toàn pipeline V10.

---

# 2. DANH SÁCH 7 TASK CỐT LÕI CỦA PHASE 01  
*(Đã bổ sung Task 00 — Lỗi Kaito còn thiếu)*

| STT | Task | Tên | Mục tiêu | Trạng thái |
|-----|------|------|-----------|------------|
| 00 | TaskLoader_00 | IMAGE_VALIDATION | Lọc ảnh, kiểm tra hợp lệ | ✔ Đã hoàn thiện |
| 01 | TaskLoader_01 | OCR_ENGINE | Đọc chữ viết tay | ✔ |
| 02 | TaskLoader_02 | CROP_ENGINE | Tách vùng bài toán – lời giải – hình vẽ | ✔ |
| 03 | TaskLoader_03 | LINE_SEGMENTATION | Tách dòng | ✔ |
| 04 | TaskLoader_04 | FORMULA_ENGINE | Làm sạch & chuẩn hóa biểu thức | ✔ |
| 05 | TaskLoader_05 | REASONING_ENGINE | Phân tích bước giải | ✔ |
| 06 | TaskLoader_06 | ASSESSMENT_ENGINE | Đánh giá đúng/sai | ✔ |

---

# 3. WORKFLOW PHASE 01 (V3)

```mermaid
flowchart TD

A[Ảnh học sinh gửi] --> B[Task 00: IMAGE VALIDATION]
B -->|Hợp lệ| C[Task 01: OCR]
B -->|Không hợp lệ| Z[STOP + báo HS]

C --> D[Task 02: CROP ENGINE]
D --> E[Task 03: LINE SEGMENTATION]
E --> F[Task 04: FORMULA ENGINE]
F --> G[Task 05: REASONING]
G --> H[Task 06: ASSESSMENT]
H --> I[Output → Phase 02]
```
# 4. SOI CHIẾU CHI TIẾT THEO 3 TẦNG

(Orion V3 vs Minh Trí V3 vs Yêu cầu thực chiến của thầy)

**4.1 Logic nghiệp vụ**
| Hạng mục           | Orion V3     | Minh Trí        | Ghi chú chuẩn hóa                             |
| ------------------ | ------------ | --------------- | --------------------------------------------- |
| Kiểm tra đúng môn  | ✔            | ✔               | Task00 flags `maybe_wrong_subject`            |
| Kiểm tra nhầm ảnh  | ✔            | ✔               | Dựa real-case từ ảnh chim, ảnh status         |
| Kiểm tra xoay      | ✔ AUTO       | ✔               | Rotation ≤ 0.8 threshold                      |
| Độ mờ ảnh          | ✔ blur_score | ✔               | Thêm tham số `blur_score < x`                 |
| Ảnh thiếu lời giải | ✔            | ✔ Yêu cầu ví dụ | Đã thêm 3 ví dụ thực chiến                    |
| Suggested action   | ✔ rõ         | ✔               | Bộ 3 hành động: REUPLOAD / CONTINUE / FORWARD |

**4.2 Kiểm tra JSON**

Không lẫn markdown

Tách input/output thành từng code block

Dùng snake_case

Không viết comment trong JSON

Tránh key dài khó code

Đã sửa theo review Minh Trí: thêm reasons[], flags{}, suggested_action

# 4.3 Kiểm tra cấu trúc file

Tất cả TaskLoader trong Phase 01 phải theo chuẩn:

1. Header
2. Purpose
3. Scope
4. Input
5. Output
6. Logic
7. Workflow
8. KPI
9. Responsible
10. Notes
Orion V3 đã sửa toàn bộ cho Task 00.

# 5. KPI CỦA PHASE 01

(Chuẩn để Trí Tâm code theo)
| Hạng mục              | Mục tiêu         |
| --------------------- | ---------------- |
| Nhận diện ảnh sai môn | ≥ 95%            |
| Nhận diện ảnh mờ      | ≥ 90%            |
| Nhận diện ảnh xoay    | ≥ 95% (90°–180°) |
| OCR accuracy          | ≥ 85%            |
| LINE accuracy         | ≥ 75%            |
| Tỉ lệ pipeline lỗi    | ≤ 3%             |

# 6. RỦI RO & CÁCH GIẢM THIỂU

Ảnh học sinh rất đa dạng → cần tập ví dụ thật từ lớp để tạo bộ mẫu.

Một số ảnh "gần mờ" có thể sai nhãn → thêm threshold động.

Task 02 (Crop) dễ bị sai nếu tập giấy xéo → cần thêm auto-correct-skew.

Task 05 Reasoning dễ hiểu sai bài chứng minh → phải phân loại dạng bài.

# 7. RESPONSIBLE

Orion: Thiết kế pipeline, chuẩn hóa tài liệu, đảm bảo đúng triết lý Kaito.

Minh Trí: Review chuyên môn, kiểm tra tính thực chiến.

Trí Tâm: Code backend và AI model.

Thầy Thắng: Người quyết định cuối cùng & cung cấp dữ liệu thực chiến.

# 8. NOTES

Phase 01 là “xương sống” — sai giai đoạn này thì toàn pipeline sai theo.

Task00 là “lá chắn đầu tiên” và bắt buộc.

Từ V3 trở đi, toàn hệ thống phải thống nhất chuẩn format của Orion V3.

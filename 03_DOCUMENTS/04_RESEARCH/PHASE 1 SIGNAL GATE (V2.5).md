
I. SƠ ĐỒ TỔNG QUÁT – PHASE 1 SIGNAL GATE (V2.5)

```yaml
          ẢNH GỐC (vở ô ly + chữ viết tay)
                         │
                         ▼
               [ PREPROCESS NHẸ ]
         (gray / bin rất nhẹ, KHÔNG clean grid)
                         │
                         ▼
          ┌──────────────────────────┐
          │   SIGNAL EXTRACTION CORE  │
          └──────────────────────────┘
            │        │        │
            │        │        │
            ▼        ▼        ▼
     Line Density  Symbol     Numeric
     Detection     Signal     Shape
     (projection)  (= + -)    Presence
            │        │        │
            └──────┬─┴─┬──────┘
                   ▼
           ┌─────────────────┐
           │  SIGNAL SCORING  │
           └─────────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │  PHASE 1 DECISION GATE  │
        └─────────────────────────┘
          │               │
          │               │
          ▼               ▼
   PASS_SIGNAL        FAIL_SIGNAL
 (Có bài làm)       (Ảnh nhiễu,
          │          chụp lệch,
          │          không phải bài)
          ▼
     ROUTE → 4V10
```
II. PHASE 1 CŨ vs PHASE 1 SIGNAL (KHÁC Ở ĐÂU?)
🔴 Phase 1 cũ (OCR-centric – đang chết)
Ảnh → clean grid → tesseract → text → regex → auto_ok


Vấn đề:

Grid chiếm ưu thế → chữ chết

OCR không ra text ⇒ toàn bộ pipeline sập

Auto_OK Gate đúng logic nhưng input rỗng

🟢 Phase 1 Signal Gate (structure-centric – còn sống)
Ảnh → signal hình học → đánh giá cấu trúc → quyết định


Điểm mấu chốt:

❌ Không đọc chữ

❌ Không cần biết “x là gì”

✅ Chỉ cần biết có bài toán đang được làm

III. SIGNAL GATE ĐỌC CÁI GÌ?
1️⃣ Line Density Signal (sống nhất)

Dùng horizontal projection

Bài làm thật → nhiều “đỉnh đều”

Ảnh rỗng / nhòe → projection phẳng

████▁▁████▁▁████▁▁████   ← bài làm
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁   ← ảnh rỗng

2️⃣ Symbol Signal (không OCR)

Detect hình dạng:

= (2 nét song song rất đặc trưng)

+ - (nét giao / nét ngang)

Không cần biết ký tự, chỉ cần hình học

👉 Đây là thứ grid không giả mạo được

3️⃣ Numeric Shape Presence

Chữ số = blob tròn / cong

Grid = đường thẳng dài

Tỷ lệ blob / line > ngưỡng ⇒ có chữ viết tay

IV. SIGNAL SCORING (rất rẻ – rất nhanh)

Ví dụ chấm điểm:

score = (
    w1 * line_density_ok +
    w2 * equal_sign_count +
    w3 * numeric_blob_ratio -
    w4 * grid_dominance
)


Không AI, không model, không GPU.

V. OUTPUT PHASE 1 (KHÔNG TEXT)
{
  "signal_lines": 14,
  "lines_with_equal": 14,
  "numeric_blob_ratio": 0.21,
  "grid_dominance": 0.58,
  "structure_ok": true,
  "phase1_pass": true,
  "route": "TO_4V10"
}


👉 Phase 1 không chấm đúng sai
👉 Chỉ trả lời “ảnh này đáng để 4V10 đọc không?”

VI. KHÁC GÌ GIẢI PHÁP MINH TRÍ V3?
|                 | Minh Trí V3      | Signal Gate      |
| --------------- | ---------------- | ---------------- |
| Vai trò Phase 1 | Co lại (20%)     | Giữ lõi (60–70%) |
| OCR             | Vẫn là trung tâm | Bị loại khỏi lõi |
| Grid vở         | Gánh nặng        | Dữ liệu          |
| 4V10            | 80%              | 30–40%           |
| Giá thành       | ↑                | ↓                |


📌 Minh Trí V3 đúng khi nói OCR không cứu được
📌 Nhưng chưa đi nốt bước: bỏ OCR khỏi Phase 1

VII. TẠI SAO TA BẮT BUỘC PHẢI THỬ CÁCH NÀY?

Vì vở ô ly là thực tế Việt Nam

Vì học sinh không viết trên giấy trắng

Vì nếu Phase 1 chết → toàn hệ sập chi phí

👉 Signal Gate là lối thoát duy nhất không tăng tiền

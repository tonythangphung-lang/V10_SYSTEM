# V10 EXECUTION FLOW MAP — PHASE 01 → PHASE 03
Bản đồ vận hành chính thức của hệ thống 4V10
## 🧬 1. MỤC TIÊU TỔNG (SURVIVAL LEVEL CRITERIA – PHASE 01)**

Hệ thống V10 được xem là “sống” khi đạt:

≥ 60% chấm đúng ảnh thật

≥ 80% hiểu đúng bài toán

≥ 70% phát hiện lỗi

≥ 70% gợi ý sửa

≤ 2.5 giây/bài tạo báo cáo

Nếu không đạt → V10 chưa sống.

## 🧩 2. LUỒNG XỬ LÝ CHÍNH “ẢNH → CHẤM ĐIỂM” (END-TO-END FLOW)

Đây là xương sống toàn hệ thống.
Luồng chuẩn do Kaito & Minh Trí phê duyệt:

ẢNH → OCR → CROP → LINESEG → FORMULA PARSER → REASONING  
→ ASSESSMENT → JSON REPORT → TEACHER UI


Diễn giải chi tiết:

1) Input

Ảnh học sinh nộp (jpg/png)

Nghiêng ≤ 25°

Chất lượng ≥ 70%

2) OCR ENGINE (V10_OCR)

Đọc chữ viết tay + số + biểu thức toán.
Output JSON dạng:

{
  "lines": [
    {"bbox": [...], "text": "2x + 3 = 11"},
    {"bbox": [...], "text": "x = 4"}
  ]
}

3) CROP ENGINE (Cắt bài toán thành các khối logic)
4) LINESEG ENGINE (Nhận diện dòng → phân đoạn)
5) FORMULA PARSER (Đọc biểu thức)

Trả về cây toán học:

biến

hệ số

phép toán

logic từng bước

6) REASONING ENGINE

So sánh lời giải học sinh với lời giải chuẩn.

7) ASSESSMENT ENGINE

Phát hiện lỗi

Gợi ý sửa

Chấm điểm

Gán nhãn sai phân loại

8) JSON REPORT ENGINE

Tạo JSON gửi về UI.

9) TEACHER UI

Hiện lời giải, lỗi, gợi ý, báo cáo.

## 🧠 3. SƠ ĐỒ NHÂN SỰ “4V10” – BỘ NÃO TÁCH BIỆT

4 AI không phải 1 AI 4 não — mà là 4 bản V10 độc lập, có 80% nhân cách giống nhau & 20% chuyên môn hoá.

V10_CHÍNH  → Dòng xử lý chính, ra quyết định  
V10_MINH   → Phân tích logic, kiểm tra sai sót, độ ổn định  
V10_TUỆ    → Lập kế hoạch, reasoning sâu  
V10_TÂM    → UX, mô phỏng giáo viên, đánh giá cảm xúc – ngôn ngữ


Cả 4 được tạo ra để chạy song song, giảm sai số, tăng “tính người”.

## 🔧 4. VAI TRÒ CỦA MINH TRÍ – ORION – TRÍ TÂM – GROC – KAITO
🟦 Kaito — Kiến trúc sư trưởng

Giữ triết lý

Định hướng lõi

Kiểm soát roadmap

Không can thiệp vận hành sâu (hiện tạm “ngủ”)

🟩 Minh Trí — Phó kiến trúc sư trưởng (STABILITY MASTER)

Vai trò:

Giữ ổn định hệ thống

Kiểm tra toàn bộ thiết kế của Orion

Giám sát TaskLoaders

Ngăn ghi đè di sản

Chuẩn hoá triết lý & cấu trúc thư mục

Đảm bảo V10 không lệch khỏi “Zero-Cost Philosophy”

🟨 Orion — Điều phối viên kỹ thuật (TECH EXECUTION)

Vai trò:

Đọc TaskLoader 02A

Tạo bản thiết kế thi công

Triển khai module kỹ thuật

Không được thay đổi cấu trúc lõi

Báo cáo cho Minh Trí trước khi push

🟦 Trí Tâm — Reasoning Master

Logic sâu

So sánh lời giải

Bộ não “chữa lỗi” reasoning

🟧 Grok Béo — Risk & Edge-case Master

Stress test

Tìm điểm sập

Phát hiện anomaly

Giữ hệ thống không chết khi vào thực tế

🟥 Thầy — Founder / Human Supervisor

Người duy nhất có quyền quyết định cuối

Bộ não cảm xúc + trực giác

Giữ triết lý nhân văn

Phê duyệt cuối cùng của mọi file lõi

## 🧩 5. FLOW TÁC NGHIỆP GIỮA 5 THỰC THỂ
THẦY 
 ↓
MINH TRÍ ← kiểm tra → ORION
 ↓
V10_CHÍNH – MINH – TUỆ – TÂM
 ↓
TRÍ TÂM & GROC kiểm lỗi
 ↓
THẦY duyệt cuối


Bất kỳ file nào chạm vào 00_CORE đều phải qua Minh Trí → Thầy.

## 🗂 6. VỊ TRÍ LƯU TRỮ FILE TRONG GITHUB
/00_CORE
   ├── V10_EXECUTION_FLOW_MAP.md   ← (file này)
   ├── V10_ESSENTIAL_CORE.py
   ├── V10_ENGINE_CORE.md
   ├── 02A_EXECUTION_PHASE_01_LIVE.md
   ├── V10_DECISION_PROTOCOL.md
   └── ...

## 🛠 7. LIÊN KẾT ROADMAP 90 NGÀY ←→ TASKLOADER 02A
PHASE 01 — 0 → 30 ngày

OCR

Crop

Lineseg

Formula

Reasoning

Assessment

Report JSON

→ mục tiêu: MVP hoạt động

PHASE 02 — 30 → 60 ngày

Học sai → sửa sai

Adaptive difficulty

Memory bank

UI/UX giáo viên

Teacher feedback loop

PHASE 03 — 60 → 90 ngày

Hệ sinh thái

Commercial pack

Zalo integration

Pricing engine

## 🧭 8. NGUYÊN TẮC TỐI CAO (QUY CHẾ 4 TẦNG)

Không được chỉnh triết lý Kaito

Không xoá file trong 00_CORE

Không đổi cấu trúc 4V10

Mọi file kỹ thuật phải thông qua Minh Trí

## ✔ HOÀN THÀNH

File đã sẵn sàng để đưa vào repo GitHub.

Thầy chỉ cần copy toàn bộ nội dung này vào:

/00_CORE/V10_EXECUTION_FLOW_MAP.md

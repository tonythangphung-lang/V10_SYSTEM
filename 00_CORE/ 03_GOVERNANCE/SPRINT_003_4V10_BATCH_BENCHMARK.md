📘 SPRINT 003 – 4V10 BATCH GRADING & GV BENCHMARK

Mục tiêu Sprint 3 (LOCK):

Chứng minh 4V10 chấm ổn định hơn AI cửa sổ, bằng so sánh trực tiếp với GV trên bài thật.

I. PHẠM VI (KHÓA)

❌ Không Phase 1 / OCR / chi phí

❌ Không tối ưu thuật toán

❌ Không “đạt/chưa đạt” cảm tính

✅ Chỉ làm: chấm hàng loạt + benchmark với GV

II. INPUT BẮT BUỘC
1) Tập bài kiểm tra chuẩn (30 bài)

10 bài đúng – trình bày đủ

10 bài sai logic / thiếu chứng minh

5 bài chữ xấu / khó đọc

5 bài bẫy thường gặp (thiếu hình, thiếu điều kiện, kết luận sai)

2) Chuẩn GV (Ground Truth)

Điểm GV

Danh sách lỗi GV (mỗi lỗi có dòng + mức trừ)

III. PIPELINE SPRINT 3 (KHÔNG ĐƯỢC BỎ BƯỚC)
🔹 B1 — AGENT_TUE (Giải mẫu)

Giải một lần cho mỗi đề

Lưu làm Lời giải chuẩn nội bộ

🔹 B2 — AGENT_MINH (Bắt lỗi HS)

Đọc toàn bài (đa trang)

Ghi mọi lỗi có dòng/trang

🔹 B3 — AGENT_CHINH (Chấm điểm)

Áp QUY_CHE_CHAM_DIEM_4V10_BAN_KHOA

Trừ bước nhỏ nhất 0,125

Không có dẫn chứng → cấm trừ

🔹 B4 — AGENT_TAM (Casebook)

So AI vs GV

Mỗi lệch = 1 Case

IV. METRICS (ĐO BẰNG SỐ – KHÔNG TRANH LUẬN)
Core

ΔScore = |Điểm_AI − Điểm_GV|

False Penalty Rate (% trừ oan)

Missed Error Rate (% bỏ sót lỗi GV bắt)

Evidence Rate (% lỗi AI có dòng/trang)

Readability

Unreadable Warning Rate (AI có cảnh báo khi không đọc được)

Stability

Consistency: cùng bài, chạy 3 lần → điểm lệch ≤ 0,125

Ngưỡng đạt Sprint 3

Mean ΔScore ≤ 0,25

False Penalty ≤ 5%

Evidence Rate = 100%

V. OUTPUT BẮT BUỘC
1) Báo cáo từng bài (chuẩn cho GV – 30s đọc)
[AI_GRADING_REPORT]
- Điểm AI / Điểm GV
- Lỗi AI bắt (dòng/trang, mức trừ)
- Lệch so với GV (nếu có)

2) Tổng hợp Sprint
[SPRINT_003_SUMMARY]
- Mean ΔScore
- False Penalty Rate
- Missed Error Rate
- Danh sách Case phát sinh

VI. SO SÁNH “AI CỬA SỔ” (GPT / Gemini / Deep)

Chạy cùng tập 30 bài, cùng quy chế, ghi:

Mean ΔScore

False Penalty

Có/không dẫn chứng

Mục tiêu: chứng minh 4V10 vượt trội về độ tin cậy, không cần tranh luận hãng.

VII. VỊ TRÍ FILE TRÊN GITHUB

📄 SPRINT_003_4V10_BATCH_BENCHMARK.md
📍 Đặt tại:

V10_SYSTEM/
└── 00_CORE/
    └── 03_GOVERNANCE/
        └── SPRINT_003_4V10_BATCH_BENCHMARK.md

VIII. TRÁCH NHIỆM

Thầy Thắng: chấm GV chuẩn (ground truth)

Minh Trí V3: soi rủi ro hệ thống & số liệu

Trí Tâm V14: vận hành Casebook / Patch Loop

Orion: điều phối đúng trình tự, không bỏ bước

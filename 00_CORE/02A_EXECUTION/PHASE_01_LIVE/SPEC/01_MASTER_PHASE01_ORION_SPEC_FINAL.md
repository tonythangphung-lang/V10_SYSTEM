# 📄 01\_MASTER\_PHASE01\_ORION\_SPEC\_FINAL\_V2.md

# FULL CONTENT — Version 2 (Optimized Cost Edition)

# Owner: Minh Trí V2 — Hybrid System (GPT + Kaito + Trí Tâm + Grok)

# \# 0. MỤC TIÊU TỔNG QUAN PHASE 01

# 

# Phase 01 chịu trách nhiệm tiền xử lý ảnh bài làm của học sinh, chuyển ảnh thành cấu trúc JSON sạch để Phase 02 (phân tích đúng/sai) sử dụng.

# 

# Nhiệm vụ chính của Phase 01:

# 

# Kiểm tra ảnh đầu vào (Task00 – Quality Gate)

# 

# OCR \& phân tách dòng chữ

# 

# Xác định layout đề – lời giải

# 

# Tách dòng – tách công thức

# 

# Chuẩn hóa công thức

# 

# Phân tích reasoning draft

# 

# Trả về JSON chuẩn → Phase 02

# 

# Tầm nhìn kiến trúc:

# 

# Bền vững, dễ mở rộng

# 

# Chi phí thấp ngay từ giai đoạn thiết kế

# 

# Không phụ thuộc model nặng

# 

# Không để lỗi Task01–Task06 phát sinh vì input xấu

# 

# \# 1. KIẾN TRÚC CAO CẤP (HIGH-LEVEL ARCHITECTURE)

# Client → Ingestion Layer → Task00 (Quality Gate)

# &nbsp;      → Task01 OCR

# &nbsp;      → Task02 Crop/Region Detection

# &nbsp;      → Task03 Line Segmentation

# &nbsp;      → Task04 Formula Parsing

# &nbsp;      → Task05 Reasoning Parsing

# &nbsp;      → Task06 Assessment Packet Builder

# &nbsp;      → Phase02 Consumer

# 

# Thành phần quan trọng:

# 

# Orchestrator: điều phối luồng Task00–Task06

# 

# Observability Layer: log, event, metrics

# 

# Error Map: quy chuẩn lỗi

# 

# Risk Matrix: đánh giá rủi ro pipeline

# 

# Task00: CỬA GÁC chi phí (chiếm 70% tối ưu toàn hệ thống)

# 

# \# 2. TASK PIPELINE (TASK00–TASK06)

# Task00 — Image Quality Gate (tử huyệt chi phí)

# 

# Reject / Warn / Accept

# 

# Cơ chế reject giúp giảm 20–40% chi phí

# 

# Ngưỡng chất lượng định nghĩa rõ trong File 11

# 

# Output chuẩn JSON

# 

# Chi tiết thuật toán nằm trong file số 11: PHASE01\_TASK00\_IMAGE\_QUALITY\_GATE\_V1.md

# 

# Task01 — OCR (Text Extraction)

# 

# Nhận input từ Task00 → chạy OCR một lần:

# 

# Output:

# 

# raw\_text

# 

# token\_list

# 

# confidence\_score

# 

# ocr\_blocks

# 

# Task02 — Region Detection / Cropping

# 

# Phân chia ảnh thành đề – lời giải – ghi chú

# 

# Dùng lightweight layout classifier

# 

# Output:

# 

# region\_boxes

# 

# region\_type

# 

# cropping\_status

# 

# Task03 — Line Segmentation

# 

# Tách từng dòng công thức

# 

# Chuẩn bị cho parsing

# 

# Output:

# 

# line\_boxes

# 

# line\_text

# 

# line\_confidence

# 

# Task04 — Formula Parsing

# 

# Chuyển từng dòng thành AST (Abstract Syntax Tree):

# 

# Output:

# 

# normalized\_formula\[]

# 

# parse\_errors\[] (nếu có)

# 

# latex\_string

# 

# Retry 1 lần nếu lỗi nhẹ.

# 

# Task05 — Reasoning Parsing

# 

# Trích xuất chuỗi suy luận

# 

# Chuẩn hóa → token logic

# 

# Output:

# 

# reasoning\_chain\[]

# 

# reasoning\_step\_confidence

# 

# Task06 — Assessment Packet Builder

# 

# Gộp tất cả thông tin từ Task01–05

# 

# Chuẩn hóa định dạng JSON

# 

# Trả JSON cho Phase02

# 

# Output:

# 

# assessment\_packet{}

# 

# final\_error\_map{}

# 

# next\_task = null

# 

# \# 3. OUTPUT CUỐI CÙNG CỦA PHASE 01

# 

# Dạng JSON:

# ```json

# {

# &nbsp; "image\_id": "IMG\_123",

# &nbsp; "trace\_id": "uuid\_456",

# &nbsp; "payload": {

# &nbsp;   "assessment\_packet": {...},

# &nbsp;   "error\_map": {...},

# &nbsp;   "normalized\_formula": \[...],

# &nbsp;   "reasoning\_chain": \[...]

# &nbsp; },

# &nbsp; "next\_task": null,

# &nbsp; "error\_code": null,

# &nbsp; "human\_review\_flag": false

# }

# ```

# \# 4. VAI TRÒ ORCHESTRATOR

# 

# Orchestrator điều khiển toàn bộ pipeline, phụ trách:

# 

# gọi đúng 7 task

# 

# merge payload

# 

# xử lý retry / fail-fast

# 

# bắn log

# 

# xử lý error map

# 

# tôn trọng rule reject/warn/accept của Task00

# 

# QUAN TRỌNG:

# 

# Nếu Task00 = reject → STOP pipeline

# 

# Nếu Task00 = warn → log + continue

# 

# Nếu Task00 = accept → continue

# 

# Chi tiết Orchestrator nằm trong file ORCHESTRATOR\_SPEC\_V2.md

# 

# \# 5. CHUẨN DỮ LIỆU PHASE 01 (JSON STANDARD)

# 

# Được định nghĩa trong file số 02.

# 

# Nguyên tắc:

# 

# Không được thay đổi key

# 

# Không đổi structure giữa các task

# 

# Không thêm field tùy tiện

# 

# Hệ thống Phase 02 phải đọc đúng 100%

# 

# Orchestrator merge theo đúng Dataflow Mapping.

# 

# \# 6. ERROR MAP (TỪ FILE 08)

# 

# Error của Phase 01 gồm 7 nhóm chính:

# 

# Nhóm	Mã	Miêu tả

# E00	Input Image	lỗi ảnh đầu vào

# E01	OCR	không nhận dạng được

# E02	Crop	vùng crop sai

# E03	Line Segment	tách dòng thất bại

# E04	Formula Parser	lỗi parse công thức

# E05	Reasoning	lỗi suy luận

# E06	Assessment Builder	lỗi assemble

# 

# Task00 mapping lỗi:

# 

# E00-01: decode error

# 

# E00-02: no text

# 

# E00-03: blur too high

# 

# E00-04: resolution too low

# 

# E00-05: angle too large

# 

# \# 7. RISK MATRIX (TỪ FILE 06)

# 

# Phase 01 có 18 rủi ro, chia thành:

# 

# High Impact → dừng pipeline

# 

# Medium Impact → retry 1

# 

# Low Impact → ghi log

# 

# Rủi ro chính ảnh hưởng chi phí:

# 

# R02: Ảnh mờ → reject

# 

# R11: OCR timeout → retry 1 lần

# 

# R18: segmentation lệch → warn

# 

# \# 8. OBSERVABILITY (FILE 05)

# Quy tắc tối ưu chi phí:

# 

# Sampling log 30–50%

# 

# Error log 100%

# 

# Task latency log đơn giản hóa (chỉ ms, không lưu input/output\_size)

# 

# Emit event:

# 

# task00\_reject\_low\_quality

# task00\_warn\_suboptimal\_image

# 

# \# 9. TEST KIT (FILE 07)

# 

# Test Kit chứa:

# 

# 6 test case Task00

# 

# 50 test case kết hợp Task01–Task06

# 

# Daily: 12 ảnh

# 

# Weekly: full suite

# 

# \# 10. DELIVERY CHECKLIST (FILE 09)

# 

# Phase 01 được phép bàn giao nếu:

# 

# 50/50 test pass

# 

# Task00 reject đúng 95% trường hợp

# 

# Không JSON nào malformed

# 

# Risk High có owner \& mitigation

# 

# Performance < 1200ms tổng

# 

# \# 11. TÍCH HỢP TASK00 VÀO MASTER SPEC

# 

# Master Spec reference trực tiếp:

# 

# “Chi tiết thuật toán và tiêu chuẩn Reject/Warn/Accept được mô tả trong PHASE01\_TASK00\_IMAGE\_QUALITY\_GATE\_V1.md.”

# 

# Task00 là nền tảng để:

# 

# giảm chi phí

# 

# ổn định pipeline

# 

# hạn chế lỗi dây chuyền

# 

# làm nhẹ load cho Orchestrator

# 

# \# 12. TƯ DUY TỐI ƯU CHI PHÍ TRONG PHASE 01

# 12.1. Cost Driver lớn nhất: Task01–Task06

# 

# → Giảm số ảnh vào các task này = giảm 20–40% chi phí.

# 

# 12.2. Task00 reject early = hiệu quả nhất

# 

# → reject ảnh mờ, nghiêng, sáng tối bất thường, noise nặng.

# 

# 12.3. Logging sampling

# 

# → Giảm 15–20% chi phí storage.

# 

# 12.4. Retry tối ưu

# 

# Chỉ retry Task01 \& Task03.

# 

# 12.5. Test kit chia daily/weekly

# 

# → Giảm compute CI/CD.

# 

# 12.6. Non-heavy architecture

# 

# Không dùng model nặng trong Phase01.

# 

# \# 13. KẾT LUẬN

# 

# Master Spec V2 là khung kiến trúc hoàn chỉnh của Phase 01:

# 

# ổn định

# 

# nhẹ

# 

# tối ưu chi phí

# 

# dễ mở rộng

# 

# dễ lập trình

# 

# dễ QA

# 

# dễ chạy thật ở quy mô 200–5000 ảnh/ngày

# 

# Task00 đóng vai trò tử huyệt — Orchestrator là não bộ — JSON Standard là xương sống.


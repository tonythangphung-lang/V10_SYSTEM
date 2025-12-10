# 📄 09_PHASE01_DELIVERY_CHECKLIST_V1_FULL.md

Version: 1.0

Module: Phase01 Delivery Checklist

Owner: delivery_team

Status: FINAL

# 1. PURPOSE

Checklist này dùng để:

Đảm bảo Phase01 đủ điều kiện để triển khai production.

Kiểm tra tất cả thành phần: Task00 → Task06, Orchestrator, Error Map, Test Kit, Observability, Risk Matrix.

Giảm rủi ro chạy thật, tránh lỗi gây tăng chi phí compute.

Đảm bảo thông tin được đồng bộ giữa team backend – ML – QA – PM.

# 2. CHECKLIST STRUCTURE

Checklist được chia làm 6 nhóm:

Spec Completeness

Implementation Completeness

Observability & Logging

Error Handling

QA Validation

Deployment Readiness

Mỗi mục gồm:
```json
{
  "item_id": "DLV_01",
  "description": "Nội dung item cần kiểm tra.",
  "status": "pending / done",
  "owner": "team or person"
}
```
# 3. SPEC COMPLETENESS CHECKLIST
DLV_01 — Orchestrator Spec hoàn chỉnh
```json
{
  "item_id": "DLV_01",
  "description": "File Orchestrator Phase01 đã đầy đủ: input/output, retry rule, fail-fast rule, human_review_flag.",
  "status": "pending",
  "owner": "orion_core"
}
```
DLV_02 — JSON Output Standard V10 hoàn tất
```json
{
  "item_id": "DLV_02",
  "description": "Tất cả cấu trúc JSON đã tuân thủ V10_SYSTEM_FORMAT.",
  "status": "pending",
  "owner": "backend_team"
}
```
DLV_03 — Test Kit Phase01 đầy đủ
```json
{
  "item_id": "DLV_03",
  "description": "Test Kit bao phủ đủ Unit, Integration, Edge Case.",
  "status": "pending",
  "owner": "qa_team"
}
```
DLV_04 — Error Map đầy đủ & không trùng mã
```json
{
  "item_id": "DLV_04",
  "description": "File 08 Error Map có đầy đủ E00–E06, không mã trùng, không mã thiếu.",
  "status": "pending",
  "owner": "orion_core"
}
```
DLV_05 — Risk Matrix chuẩn & đồng bộ
```json
{
  "item_id": "DLV_05",
  "description": "Risk Matrix liên kết chuẩn với Error Map & Test Kit.",
  "status": "pending",
  "owner": "risk_management_team"
}
```
# 4. IMPLEMENTATION CHECKLIST
DLV_06 — Task00 Image Quality Gate hoạt động đúng
```json
{
  "item_id": "DLV_06",
  "description": "Reject, warn và pass hoạt động đúng rule; error_code đúng.",
  "status": "pending",
  "owner": "ml_team"
}
```
DLV_07 — OCR Task01 hoạt động theo spec
```json
{
  "item_id": "DLV_07",
  "description": "OCR trả text đúng format, handle empty, noise, timeout.",
  "status": "pending",
  "owner": "ml_team"
}
```
DLV_08 — Region Detection Task02 chuẩn
```json
{
  "item_id": "DLV_08",
  "description": "region[], crop box, type detection hoạt động đúng.",
  "status": "pending",
  "owner": "ml_team"
}
```
DLV_09 — Line Segmentation Task03 đúng chuẩn
```json
{
  "item_id": "DLV_09",
  "description": "Số dòng, thứ tự dòng, retry rule đúng.",
  "status": "pending",
  "owner": "ml_team"
}
```
DLV_10 — Formula Parsing Task04 đúng luồng
```json
{
  "item_id": "DLV_10",
  "description": "normalized_formula + AST phải tạo thành công theo spec.",
  "status": "pending",
  "owner": "backend_team"
}
```
DLV_11 — Reasoning Task05
```json
{
  "item_id": "DLV_11",
  "description": "reasoning_chain đúng format và thứ tự logic.",
  "status": "pending",
  "owner": "backend_team"
}
```
DLV_12 — Packet Builder Task06
```json
{
  "item_id": "DLV_12",
  "description": "Assessment packet phải có đủ formula + reasoning + misc data.",
  "status": "pending",
  "owner": "backend_team"
}
```
# 5. OBSERVABILITY CHECKLIST
DLV_13 — Event tracking đủ 9 event
```json
{
  "item_id": "DLV_13",
  "description": "pipeline_start → pipeline_end_fail phải được emit đầy đủ.",
  "status": "pending",
  "owner": "observability_team"
}
```
DLV_14 — Log sampling hoạt động đúng 30% rule
```json
{
  "item_id": "DLV_14",
  "description": "task_request và task_response phải tuân thủ sampling 30%.",
  "status": "pending",
  "owner": "observability_team"
}
```
DLV_15 — Error Log 100%
```json
{
  "item_id": "DLV_15",
  "description": "Mọi lỗi phải luôn được ghi log, không bỏ sót.",
  "status": "pending",
  "owner": "observability_team"
}
```
# 6. ERROR HANDLING CHECKLIST
DLV_16 — Retry rule logic chính xác
```json
{
  "item_id": "DLV_16",
  "description": "Task01, Task03, Task04 retry đúng số lần và điều kiện.",
  "status": "pending",
  "owner": "backend_team"
}
```
DLV_17 — Fail-fast đúng trigger
```json
{
  "item_id": "DLV_17",
  "description": "Task00 và E06-01 phải fail ngay lập tức.",
  "status": "pending",
  "owner": "backend_team"
}
```
DLV_18 — human_review_flag hoạt động chuẩn
```json
{
  "item_id": "DLV_18",
  "description": "Flag bật đúng theo Risk Matrix + Error Map.",
  "status": "pending",
  "owner": "backend_team"
}
```
# 7. QA VALIDATION CHECKLIST
DLV_19 — 100% test-case của Test Kit phải pass
```json
{
  "item_id": "DLV_19",
  "description": "Unit + Integration + Edge-case phải đạt 100%.",
  "status": "pending",
  "owner": "qa_team"
}
```
DLV_20 — Edge Case Library được implement đầy đủ
```json
{
  "item_id": "DLV_20",
  "description": "Toàn bộ case trong File 04 đã được xử lý đúng.",
  "status": "pending",
  "owner": "qa_team"
}
```
# 8. DEPLOYMENT READINESS CHECKLIST
DLV_21 — Tài liệu bàn giao đầy đủ
```json
{
  "item_id": "DLV_21",
  "description": "Tất cả spec (01–12) + versioning đã đầy đủ.",
  "status": "pending",
  "owner": "pm_team"
}
```
DLV_22 — Config & environment đã thiết lập
```json
{
  "item_id": "DLV_22",
  "description": "config cho Phase01 (retry, timeout, sampling) đã được set.",
  "status": "pending",
  "owner": "backend_team"
}
```
DLV_23 — Staging thử nghiệm xong
```json
{
  "item_id": "DLV_23",
  "description": "Pipeline chạy thử trên staging với 200 ảnh.",
  "status": "pending",
  "owner": "qa_team"
}
```
DLV_24 — Quy trình rollback
```json
{
  "item_id": "DLV_24",
  "description": "Rollback plan khi lỗi production.",
  "status": "pending",
  "owner": "devops_team"
}
```
# 9. FINAL NOTES

Checklist này là bắt buộc trước khi đưa Phase01 vào production.

Bất kỳ mục nào còn “pending” → không được triển khai.

Dùng checklist này mỗi lần update version Phase01.

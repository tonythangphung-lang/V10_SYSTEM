# PHASE01_JUDGEMENT_ROOTCAUSE_AND_FIX_V1
Status: DRAFT
Owner: Thầy Phùng Quyết Thắng (final decision)
Execution Lead: Trí Tâm V15 (Phase01 commander)
Scope: Phase01_V6.1 + Phase01.5 (non-breaking)

## 1) Executive Summary
- Hiện tượng: 16 ảnh → 100% judgement=UNCERTAIN → routing to 4V10.
- Kết luận: Đây là hành vi phù hợp BASELINE SAFE MODE của Phase01_V6.1 (chạy thật để lộ bottleneck).
- Bệnh gốc: JUDGEMENT không có “simple-safe OK region” (thiếu AUTO_OK/fast path + thiếu tier/score).
- Ưu tiên sửa: triển khai Phase01.5 (AUTO_OK_GATE) + chuẩn hoá reason_code + test kit chống false-positive.

## 2) Evidence (from production run)
- Pipeline chạy end-to-end.
- 100% UNCERTAIN với cả ảnh xấu và ảnh đẹp.
- reason hiện tại quá chung, gây hiểu nhầm như “bug”.

## 3) Root Cause
- JUDGEMENT bị nhị phân hoá “OK vs UNCERTAIN” nhưng không có định nghĩa OK cho bài rất dễ.
- Thiếu lớp lọc “AUTO_OK” dựa trên whitelist + confidence + cấu trúc.
- Thiếu tiering (HIGH/MED/LOW) và reason_code.

## 4) Decision Tree (Target)
```yaml
INPUT IMAGE
  |
[Task00 - Hard Reject?]
  |YES -> REJECT (request rescan)
  |NO
  v
[OCR + Invariants + DarkFlags]
  |
[AUTO_OK_GATE pass?]
  |YES -> OK_MINIMAL (fast_grade) + auto_ok=true + END
  |NO
  v
[Confidence Tier]
  |LOW or timeout -> UNCERTAIN -> route 4V10
  |MED/HIGH -> (optional Phase01 reasoning) else -> route 4V10
```

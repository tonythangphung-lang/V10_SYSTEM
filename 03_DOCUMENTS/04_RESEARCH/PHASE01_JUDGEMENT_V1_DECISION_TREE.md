# PHASE01_JUDGEMENT_V1_DECISION_TREE

**Status:** Draft → Implement-Ready  
**Owner (Implementation):** Trí Tâm V15  
**Owner (Review/QA):** Minh Trí V3 (cửa sổ giám sát)  
**Scope:** Phase01_V6.1 / Phase01.5 (AUTO_OK Gate)  
**Goal:** Chữa tận gốc hiện tượng **“always UNCERTAIN → route 4V10”** bằng cơ chế JUDGEMENT có **vùng “đủ chắc để tự xử”** nhưng **zero false-positive**.

---

## 0) Bối cảnh & Bệnh gốc cần chữa

### Hiện tượng
- Ảnh đẹp vẫn trả về `judgement=UNCERTAIN`
- Hệ thống route sang 4V10 gần như 100%

### Bệnh gốc (Root Cause)
1) JUDGEMENT hiện tại thiên về **SAFE BASELINE**: “không chắc = không làm” → luôn UNCERTAIN.  
2) AUTO_OK kiểu “page-level, số dòng ít” không phù hợp bài Việt Nam dạng **multi-problem page** (1 trang 10–30 phép tính).  
➡️ Nếu không có **segmentation-first**, gate sẽ loại sai hàng loạt.

### Triết lý đúng
Phase01 chỉ được “OK / kết luận” khi đủ 3 điều kiện:
1) **Tái tạo được** (parse được điều HS viết)  
2) **Kiểm chứng được** (verify đúng/ sai theo phép tính)  
3) **Không mập mờ** (không gạch xóa/ghi đè/2 đáp án)

Thiếu bất kỳ điều kiện nào → **UNCERTAIN** (route 4V10) hoặc **REJECT** (chụp lại) nếu lỗi chụp.

---

## 1) Output Contract đề xuất (để code hóa thống nhất)

Mọi quyết định JUDGEMENT phải trả:

```json
{
  "judgement_state": "OK|UNCERTAIN|REJECT",
  "reason_code": "STRING_ENUM",
  "trace_id": "TRACE_*",
  "evidence": {
    "image_quality": {},
    "ocr": {},
    "segmentation": {},
    "parse": {},
    "verify": {}
  },
  "next_action": {
    "type": "RESCAN|ROUTE_4V10|ENABLE_MODULE|LOWER_SCOPE|MANUAL_REVIEW|NONE",
    "instructions": "string",
    "owner": "STUDENT|TEACHER|SYSTEM|V15",
    "retry_policy": "IMMEDIATE|AFTER_RESCAN|AFTER_FIX|NO_RETRY"
  }
}
```
## 2) Decision Tree — JUDGEMENT V1 (ASCII)
```json
{
  "judgement_state": "OK|UNCERTAIN|REJECT",
  "reason_code": "STRING_ENUM",
  "trace_id": "TRACE_*",
  "evidence": {
    "image_quality": {},
    "ocr": {},
    "segmentation": {},
    "parse": {},
    "verify": {}
  },
  "next_action": {
    "type": "RESCAN|ROUTE_4V10|ENABLE_MODULE|LOWER_SCOPE|MANUAL_REVIEW|NONE",
    "instructions": "string",
    "owner": "STUDENT|TEACHER|SYSTEM|V15",
    "retry_policy": "IMMEDIATE|AFTER_RESCAN|AFTER_FIX|NO_RETRY"
  }
}
```

JUDGEMENT_V1 (Phase01.5 compatible, non-breaking)
Legend:
- State: OK | UNCERTAIN | REJECT
- Output: state, reason_code, evidence, next_action
```yaml
[START]
  |
  v
(T00) IMAGE_QUALITY_CHECK ?
  |-- FAIL --> REJECT
  |            reason_code: REJECT_IMAGE_QUALITY
  |            evidence: {blur_score, crop_missing, glare, skew}
  |            next_action: RESCAN (template)
  |
  '-- PASS --> (A) OCR_PRIMARY
                |
                v
        (A1) OCR_CONF >= TH_OCR ?
          |-- NO --> (A2) PRE_SCAN_DENOISE then RE-OCR once
          |           |
          |           '-- still < TH_OCR --> UNCERTAIN
          |                              reason_code: UNCERTAIN_OCR_LOW_CONF
          |                              next_action: ROUTE_4V10
          |
          '-- YES --> (B) SEGMENTATION_V2 (SEGMENT-FIRST for multi-problem pages)
                       |
                       v
              (B1) SEGMENT_OK ?
                |-- NO --> UNCERTAIN
                |          reason_code: UNCERTAIN_MULTI_PROBLEM_UNSEGMENTED
                |          next_action: ENABLE_MODULE segmentation_v2 (tune)
                |
                '-- YES --> For each segment Si in segments:
                             |
                             v
                     (C) NORMALIZE_SIGNS (minus_normalizer_v2)
                        |
                        v
                     (C1) SIGN_AMBIGUOUS ?
                        |-- YES --> UNCERTAIN
                        |           reason_code: UNCERTAIN_SIGN_AMBIGUOUS
                        |           next_action: ENABLE_MODULE minus_normalizer_v2 (alt parses)
                        |
                        '-- NO --> (D) PARSE_SIMPLE_EXPR ?
                                   |
                                   |-- NO --> UNCERTAIN
                                   |          reason_code: UNCERTAIN_PARSE_FAIL
                                   |          next_action: ROUTE_4V10_WITH_EVIDENCE
                                   |
                                   '-- YES --> (E) VERIFY_SUPPORTED ?
                                              |
                                              |-- NO --> UNCERTAIN
                                              |          reason_code: UNCERTAIN_VERIFY_NOT_SUPPORTED
                                              |          next_action: ROUTE_4V10_WITH_EVIDENCE
                                              |
                                              '-- YES --> (F) VERIFY_STRICT
                                                         |
                                                         |-- MATCH --> OK
                                                         |           reason_code: OK_RECONSTRUCT_VERIFIED
                                                         |           next_action: NONE
                                                         |
                                                         '-- MISMATCH --> (F1) MISMATCH_LADDER
                                                                      |
                                                                      |-- ambiguity/gạch xóa/2 đáp án? --> UNCERTAIN
                                                                      |        reason_code: UNCERTAIN_AMBIGUITY_OVERWRITE
                                                                      |        next_action: MANUAL_REVIEW or RESCAN
                                                                      |
                                                                      |-- OCR_STABLE? (token_conf high + alt_ocr agrees)
                                                                      |        |
                                                                      |        |-- YES --> OK (student error confirmed)
                                                                      |        |         reason_code: OK_STUDENT_ERROR_CONFIRMED
                                                                      |        |         next_action: NONE (or FEEDBACK)
                                                                      |        |
                                                                      |        '-- NO --> UNCERTAIN
                                                                      |                  reason_code: UNCERTAIN_VERIFY_MISMATCH_OCR_SUSPECTED
                                                                      |                  next_action: ROUTE_4V10_WITH_EVIDENCE


[FINAL AGGREGATION]

If all segments OK and no cross-dependency between segments:
    state=OK
    reason_code=OK_ALL_SEGMENTS_VERIFIED
Else:
    state=UNCERTAIN
    reason_code=UNCERTAIN_SOME_SEGMENTS
    next_action=ROUTE_4V10_WITH_SEGMENT_EVIDENCE
```
## 3) Reason Codes (V1)
### REJECT (hard stop)
```yaml
REJECT_IMAGE_QUALITY
```
### UNCERTAIN (route 4V10 / enable module)
```yaml
UNCERTAIN_OCR_LOW_CONF

UNCERTAIN_MULTI_PROBLEM_UNSEGMENTED

UNCERTAIN_SIGN_AMBIGUOUS

UNCERTAIN_PARSE_FAIL

UNCERTAIN_VERIFY_NOT_SUPPORTED

UNCERTAIN_VERIFY_MISMATCH_OCR_SUSPECTED

UNCERTAIN_AMBIGUITY_OVERWRITE

UNCERTAIN_SOME_SEGMENTS
```
### OK
```yaml
OK_RECONSTRUCT_VERIFIED

OK_STUDENT_ERROR_CONFIRMED

OK_ALL_SEGMENTS_VERIFIED
```
## 4) Mapping — reason_code → action (để hệ thống “biết phải làm gì tiếp”)
```yaml

| reason_code                             | next_action.type | instructions                                                         | owner   | retry_policy |
| --------------------------------------- | ---------------- | -------------------------------------------------------------------- | ------- | ------------ |
| REJECT_IMAGE_QUALITY                    | RESCAN           | Chụp lại theo template: đủ 4 góc, không rung, không chói, giấy phẳng | STUDENT | AFTER_RESCAN |
| UNCERTAIN_OCR_LOW_CONF                  | ROUTE_4V10       | OCR thấp sau 1 lần pre-scan; gửi 4V10 xử lý chuyên sâu               | SYSTEM  | NO_RETRY     |
| UNCERTAIN_MULTI_PROBLEM_UNSEGMENTED     | ENABLE_MODULE    | Bật/tune segmentation_v2; nếu vẫn fail → route 4V10                  | V15     | AFTER_FIX    |
| UNCERTAIN_SIGN_AMBIGUOUS                | ENABLE_MODULE    | minus_normalizer_v2 + thử 2–3 parse ứng viên                         | V15     | AFTER_FIX    |
| UNCERTAIN_PARSE_FAIL                    | ROUTE_4V10       | Parser ngoài whitelist; route 4V10 kèm tokens+conf+crops             | SYSTEM  | NO_RETRY     |
| UNCERTAIN_VERIFY_NOT_SUPPORTED          | ROUTE_4V10       | Dạng toán ngoài khả năng verify Phase01                              | SYSTEM  | NO_RETRY     |
| UNCERTAIN_VERIFY_MISMATCH_OCR_SUSPECTED | ROUTE_4V10       | Mismatch nhưng OCR không ổn định; tránh oan sai                      | SYSTEM  | NO_RETRY     |
| UNCERTAIN_AMBIGUITY_OVERWRITE           | MANUAL_REVIEW    | Có gạch xóa/ghi đè; yêu cầu GV xem hoặc HS chụp lại trang sạch       | TEACHER | AFTER_RESCAN |
| OK_RECONSTRUCT_VERIFIED                 | NONE             | Đã chấm OK (verified)                                                | SYSTEM  | NO_RETRY     |
| OK_STUDENT_ERROR_CONFIRMED              | NONE             | Sai chắc chắn (OCR stable), log để feedback                          | SYSTEM  | NO_RETRY     |

```
## 5) Pseudo-code (không code thật) — reconstruct_ok_gate()
```yaml
function reconstruct_ok_gate(image):

  # 0) Hard reject: only capture issues
  if fail_image_quality(image):
      return REJECT(REJECT_IMAGE_QUALITY)

  # 1) OCR primary
  ocr = run_ocr(image)

  if ocr.conf_avg < TH_OCR:
      ocr2 = pre_scan_denoise_then_ocr(image)
      if ocr2.conf_avg < TH_OCR:
          return UNCERTAIN(UNCERTAIN_OCR_LOW_CONF, action=ROUTE_4V10)
      ocr = ocr2

  # 2) Segmentation-first (critical)
  segments = segmentation_v2(image, ocr)
  if segments.status != "OK" or segments.count == 0:
      return UNCERTAIN(UNCERTAIN_MULTI_PROBLEM_UNSEGMENTED, action=ENABLE_MODULE)

  # 3) Per-segment strict gate
  seg_results = []
  for seg in segments:
      seg_ocr = run_ocr(seg.crop)
      tokens = minus_normalizer_v2(seg_ocr.tokens)

      if sign_ambiguous(tokens):
          seg_results.append(UNCERTAIN(UNCERTAIN_SIGN_AMBIGUOUS))
          continue

      expr = parse_simple_expr(tokens)  # whitelist only
      if expr == FAIL:
          seg_results.append(UNCERTAIN(UNCERTAIN_PARSE_FAIL))
          continue

      if not verify_supported(expr):
          seg_results.append(UNCERTAIN(UNCERTAIN_VERIFY_NOT_SUPPORTED))
          continue

      if verify_strict(expr) == MATCH:
          seg_results.append(OK(OK_RECONSTRUCT_VERIFIED))
          continue

      # mismatch ladder
      if has_overwrite_or_ambiguity(seg.crop):
          seg_results.append(UNCERTAIN(UNCERTAIN_AMBIGUITY_OVERWRITE))
          continue

      stable = ocr_stability_check(seg.crop)  # alt_ocr agrees + token_conf high
      if stable:
          seg_results.append(OK(OK_STUDENT_ERROR_CONFIRMED))
      else:
          seg_results.append(UNCERTAIN(UNCERTAIN_VERIFY_MISMATCH_OCR_SUSPECTED))

  # 4) Aggregate
  if all_ok(seg_results) and no_cross_dependency(seg_results):
      return OK(OK_ALL_SEGMENTS_VERIFIED, details=seg_results)
  else:
      return UNCERTAIN(UNCERTAIN_SOME_SEGMENTS, action=ROUTE_4V10_WITH_EVIDENCE, details=seg_results)
```
## 6) KPI & Quality Gates (không thương lượng)
### KPI bắt buộc báo cáo mỗi batch
```yaml
auto_ok_rate (OK/page và OK/segment)

route_4v10_rate

reject_rate

reason_code_histogram (top 5)

lines_total / segments_total / segments_verified

latency p50/p95
```
### Quality Gate (tuần đầu)
```yaml
False-positive auto OK = 0 (không được “OK” khi chưa chắc)

Có thể chấp nhận false-negative (ảnh sạch vẫn route) để đảm bảo an toàn
```
## 7) Test Kit V1 (tối thiểu 24 case)
### A. Segmentation
```yaml
Trang 20 phép tính, nét rõ

Trang 20 phép tính, lệch góc

2 cột trái/phải

Có tiêu đề TH1/TH2

Có 1 dòng bị gạch xóa
```
### B. Minus/sign
```yaml
(-5) - (-3)

10 - (-3)

dấu “−” dài

“- 5” (dấu cách)

“-(-5)” (ngoặc sát)
```
### C. OCR low conf
```yaml
mờ nhẹ

chói sáng

chữ nhỏ

bóng tay che
```
### D. Verify mismatch
```yaml
HS sai rõ ràng, OCR chắc

OCR dễ nhầm 8↔9

OCR dễ nhầm 1↔7

mất ngoặc gây mismatch
```
### E. Out-of-scope
```yaml
có chữ “giải thích”

có x/y

có căn √

phân số viết tay
```
### F. Regression
```yaml
23–24) 2 ảnh từng pass trước đó (để chống vỡ)
```
## 8) Báo cáo chuẩn (V15 gửi Thầy Thắng + Minh Trí V3)
```yaml
REPORT_JUDGEMENT_V1 — Batch <date/time>
- total_images: X
- OK_pages: a (a/X)
- OK_segments: s_ok / s_total
- UNCERTAIN: b (b/X)
- REJECT: c (c/X)
- route_4v10_rate: b/X
- top_reason_codes:
  1) <code>: n
  2) <code>: n
  3) <code>: n
- changes_applied:
  - <module>: <what changed>
- evidence:
  - trace_id samples: [...]
  - before/after KPI: ...
```
## 9) Rollout plan 48h (Spiral Loop)

### Day 1 (chữa nghẽn gốc):
``yaml
1) segmentation_v2 (tách dòng/cụm) + log segments_total/lines_total

2) minus_normalizer_v2

3) chạy testkit nhóm A/B + 3 ảnh đẹp đại diện

4) báo cáo histogram reason_code trước/sau
```
### Day 2 (mismatch ladder):
```yaml
5) ocr_stability_check (alt OCR RHS + token_conf)
6) mismatch policy: tuần đầu mismatch → route 4V10 trừ khi “stable”
7) báo cáo giảm route_4v10_rate trên ảnh sạch + giữ false-positive=0
```
## 10) Non-goals (để tránh lạc đường)
```yaml
Không làm “giải thích dài” trong Phase01 (để chi phí rẻ)

Không cố xử lý dạng toán ngoài whitelist

Không tối ưu hạ tầng trước khi thông nghẽn JUDGEMENT
```
## 11) Kết luận
```yaml
Chìa khóa để Phase01 thoát “always UNCERTAIN” là:

Segmentation-first + per-segment verify (không gate theo “≤3 dòng” page-level)

Minus normalization để giảm false uncertainty

Mismatch ladder để tránh oan sai và vẫn mở dần coverage
```

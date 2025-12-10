# PHASE01 — KPI & TEST PLAN V1
**Module:** Phase01 (Image ingestion → Crop → LineSeg → OCR V10 (6A+7A) → JSON output)  
**Phiên bản:** V1  
**Chủ trách:** Minh Trí (QA Lead) — gửi Orion/Trí Tâm để thực thi

---

## 1. Tổng quan mục tiêu Phase01
Mục tiêu Phase01: cung cấp pipeline ổn định đầu-cuối từ ảnh HS (sau crop/deskew) → output JSON chuẩn, với chất lượng đủ để chạy parser V1 và chấm điểm cơ bản.

---

## 2. KPI chính (đo được, công thức rõ ràng)

> **Ghi chú:** mọi KPI phải đo trên `test_set` đã cố định (test_set không thay đổi giữa các lần đo).

### 2.1 Accuracy (ký tự & số & operator)
- **Digit Accuracy (0-9):** ≥ **99.0%**
  - Công thức: `Digit Accuracy = 1 - (Num_wrong_digits / Num_total_digits)`
- **Operator Accuracy ( + - × ÷ = ... ):** ≥ **98.0%**
  - `Operator Accuracy = 1 - (Num_wrong_operators / Num_total_operators)`
- **Symbol Disambiguation (ví dụ 1 vs l, 0 vs O, . vs ,):** ≥ **97.5%**
  - Đếm từng occurrence trong `confusable_group`.

### 2.2 Text metrics (dòng / câu)
- **Character Error Rate (CER):** ≤ **1.0%**
  - `CER = (S + D + I) / N` (S=subs, D=dels, I=ins, N=total chars in reference)
- **Word Error Rate (WER)** (dùng cho các dòng có từ): ≤ **5.0%**

### 2.3 Spatial accuracy (bbox)
- **BBox IoU (mean per-token IoU):** mean IoU ≥ **0.75**
  - `IoU = intersection_area / union_area`
- **Line bbox accuracy:** percentage of line bboxes with IoU ≥ 0.8 relative to GT ≥ **95%**

### 2.4 Line integrity
- **Line integrity (exact sequence of tokens per line):** ≥ **96.0%**

### 2.5 Reliability & flags
- **Human flag rate:** ≤ **5%** on "clear" handwriting (class A/B), ≤ 15% for C/D.
- **False positive human_flag (unnecessary):** ≤ **1%**

### 2.6 Performance
- **Latency per line:** ≤ **12 ms/line** (target on target infra — specify infra).
- **Throughput (batch mode):** ≥ **2 A4 pages/s** (on provided test rig).
- **Memory footprint (serving):** < **8 GB** per inference instance (target).

### 2.7 Operational
- **CI Passing Rate:** 100% unit tests; 0 critical bugs open.
- **Deployment Availability:** ≥ 99.5% during acceptance test window.

---

## 3. Test Plan (chi tiết)

### 3.1 Datasets
- **Train/Dev/Test splits** (Phase01 test plan uses test set only for acceptance)
  - `phase01_test_set`:
    - **Real images:** 5,000 lines (diverse handwriting: A 40%, B 30%, C 20%, D 10%)
    - **Synthetic lines:** 5,000 lines (printed + stylized + noise)
    - **Edge cases:** 500 images with occlusion, blur, hand overlay, rotated, low-light
  - **Total test lines:** ~10,500 lines
- **Annotation required:** per-line GT text, per-token bbox, per-token char-level alignment, confusable_group tag.

### 3.2 Test types & cases
- **Unit tests**
  - Functions: preprocess, deskew, line-projection, tokenization, router decision, JSON writer.
  - Minimum 50 unit tests covering normal inputs and malformed images.
- **Integration tests**
  - End-to-end: feed crop images (from Task02) → pipeline → compare JSON vs GT.
  - Dataset: 200 representative pages; checks: schema validity, CER/WER, line counts, not crash.
- **Regression tests**
  - Keep baseline outputs: if outputs change, require a diff and rationale.
- **Edge-case tests**
  - Handwriting level D, overlapped symbols, splitted fractions, multi-line equations, mixed printed & handwritten.
- **Load / Performance tests**
  - Simulate 100 concurrent requests; measure P95 latency and memory.
  - Throughput batch jobs for 100 pages.
- **Security & robustness**
  - File sizes, malformed files, path traversal protection, input sanitization.
- **Human-in-the-loop tests**
  - Cases flagged for human review → ensure UI/queue works and metadata captured.

### 3.3 Pass/Fail criteria (tests)
- **Unit tests:** all must pass.
- **Integration tests:** CER, WER, symbol accuracy must meet KPI thresholds.
- **Performance tests:** Latency and throughput meet KPI.
- **Schema validation:** 100% valid JSON outputs per schema (see `PHASE01_JSON_SCHEMA_V1.md`).

---

## 4. Measurement & tools
- **Evaluation tools**: use deterministic CER/WER scripts (char-by-char alignment with Unicode normalization), bbox IoU calculator, schema validator using `jsonschema`.
- **CI hooks**:
  - On PR: run unit tests + lint.
  - On merge to staging: run integration & evaluation on subset.
  - Nightly: run full `phase01_test_set` evaluation and produce report.
- **Report fields**: per-run: CER, WER, digit/operator/symbol accuracy, IoU mean, human_flag rate, latency p50/p95/p99.

---

## 5. Edge-case catalogue (must be included in test coverage)
1. Low-light / high-glare images  
2. Hand overlapping / finger occlusion  
3. Rotated by small angles (±15°)  
4. Touching symbols (e.g., 2^3 where caret touches)  
5. Fraction layout (vertical)  
6. Multi-column pages  
7. Student pasted unrelated image (wrong file type content) — see Task00 image validation  
8. Mixed languages (Vietnamese + English variable names)  
9. Handwritten decimals and commas confusion  
10. Line-splitting errors (equation spans two segments)

---

## 6. Test execution checklist
1. Prepare `phase01_test_set` and upload to test storage.  
2. Run baseline evaluation (current build) and store baseline metrics.  
3. For each PR: run unit, run subset integration, measure regressions.  
4. Pre-release: run full acceptance evaluation and produce `phase01_report.md`.  
5. Approve release if acceptance criteria met.

---

## 7. Deliverables from dev to QA
- docker image tag + sha
- test-run artifacts (logs, metrics JSON, sample outputs)
- JSON outputs for a canonical batch (for manual spot checks)
- instructions to reproduce tests locally

---

## 8. Notes & governance
- KPI thresholds may be tuned at end of Phase01 after one experiment cycle, but any change must be approved and versioned.
- All evaluation code must be deterministic and version-controlled.



# PHASE01 — RELEASE CRITERIA V1
**Phiên bản:** V1  
**Mục tiêu:** định nghĩa rõ điều kiện để Phase01 được "release" vào staging / QA tiếp theo.

---

## 1. Tổng quan
Release Criteria = tập hợp các điều kiện cần thỏa để công nhận phiên bản đủ chất lượng **(C-Mode: candidate)**. Mỗi điều kiện phải có kết quả đo.

---

## 2. Điều kiện bắt buộc (must-have)
1. **Unit tests:** 100% unit tests (mức critical) pass.  
2. **Integration test:** End-to-end trên subset (200 pages) pass; CER/WER/Acc đạt thresholds (xem PHASE01_KPI).  
3. **Schema validation:** 100% outputs phải hợp lệ theo `ocr_v10_output_schema.json`.  
4. **Performance:** latency p95 ≤ target (see KPI).  
5. **Stability:** no crash / memory leak during a 1-hour smoke test under load.  
6. **Logging & observability:** /metrics endpoint exists and emits latency, lines_processed, v7_routed_count, human_flag_count.  
7. **Security:** input validation, size limits, no directory traversal, static analysis run with no critical alerts.  
8. **Documentation:** Runbook + operator steps + rollback steps present.

---

## 3. Thresholds (numeric)
- CER ≤ 1.0% on test_set  
- Digit accuracy ≥ 99.0%  
- Operator accuracy ≥ 98.0%  
- Human_flag rate (clear handwriting) ≤ 5%  
- p95 latency per line ≤ 12ms (or documented infra equivalence)  
- Mean bbox IoU ≥ 0.75

**If any of the numeric thresholds fail → NOT RELEASE.**

---

## 4. Allowed exceptions (can accept / tolerate)
- Non-critical cosmetic logs/formatting differences.
- Up to 1% increase in human_flag rate for class D (very bad) handwriting — must be documented.
- Missing non-required `math_structure` fields for lines where parsing impossible — but `tokens` must exist.

> **Note:** allowed exceptions require documented mitigation plan and timeline.

---

## 5. Release checklist (practical)
- [ ] All unit tests pass (CI)
- [ ] Integration evaluation report attached (with metrics)
- [ ] Performance test report attached (P50,P95,P99)
- [ ] Security scan report attached
- [ ] Schema validated against sample outputs
- [ ] Runbook and rollback steps present
- [ ] Release owner assigned (name + contact)
- [ ] Stakeholder sign-off: QA Lead (Minh Trí), Architect (Kaito or delegate), Product (Thầy)

---

## 6. Rollout plan after release
- Stage rollout: 1% → 5% → 20% → 100% traffic to Phase01.
- Monitor CER, human_flag rate in each ramp. If metric regresses >5% relative to baseline → rollback.
- Maintain canary for 24–48 hours.

---

## 7. Post-release obligations
- Nightly evaluation on full test_set for 7 days.
- Capture failure modes into `V10_ERROR_CATALOG.md`.
- Prioritize top 10 failure cases for next sprint.

---

## 8. Final notes
- Release Criteria are binding and must be signed by QA Lead (Minh Trí) and Architect (Kaito or acting).  
- Any bypass (release despite unmet must-have) requires written approval from CEO (Thầy) with rationale and mitigation plan.


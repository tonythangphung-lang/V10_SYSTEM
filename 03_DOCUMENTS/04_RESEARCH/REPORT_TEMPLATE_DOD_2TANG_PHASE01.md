# PHASE01 REPORT — DoD 2 Tầng (v1.0)
> Engine: <engine_name>  
> Run date: <YYYY-MM-DD HH:MM>  
> Dataset: <sample_dir / batch_name>  
> Notes: <ngắn gọn>

---

## 1) CONFIG (bắt buộc ghi rõ)
- ocr_conf source: <how computed>
- digits definition: <regex/count rule>
- ops definition: <list of operators counted: + - x : = ( ) ...>
- eq_count definition: <how '=' counted>
- lines_total definition: <how segmented>
- lines_used definition: <filters used>
- valid_equation grammar: `a ± b = c` (allow negative, allow parentheses)
- parse_rate = valid_equations / lines_used
- consistency_pass_rate = (# eq with LHS==RHS) / valid_equations
- grid_dense metric (optional): <grid_ratio or other>
- ink metric (optional): <ink_ratio or other>

---

## 2) THRESHOLDS (DoD)
### DoD-A (ROUTING OK)
- PASS_SOFT_A: ocr_conf ≥ 0.12 AND digits ≥ 8 AND ops ≥ 3 AND eq_count ≥ 1
- PASS_HARD_A: ocr_conf ≥ 0.22 AND digits ≥ 8 AND ops ≥ 3 AND eq_count ≥ 2
- FAIL_A: otherwise

### DoD-B (READY TO GRADE)
> Only evaluate DoD-B if PASS_SOFT_A or PASS_HARD_A
- PASS_SOFT_B:
  - PASS_SOFT_A
  - valid_equations ≥ 1
  - parse_rate ≥ 0.30
  - consistency_pass_rate ≥ 0.60
- PASS_HARD_B:
  - PASS_HARD_A
  - valid_equations ≥ 3
  - parse_rate ≥ 0.50
  - consistency_pass_rate ≥ 0.80
  - consistency_fail_critical = 0

---

## 3) SUMMARY (batch)
- total_images: <N>
- PASS_HARD_A: <n>
- PASS_SOFT_A: <n>
- FAIL_A: <n>
- PASS_HARD_B: <n>
- PASS_SOFT_B: <n>
- FAIL_B: <n>
- SKIP_B (because FAIL_A): <n>

### Distribution notes
- common_fail_reasons_A: <list>
- common_fail_reasons_B: <list>
- dense_images_count (optional): <n>
- recapture_recommended (optional): <n>

---

## 4) PER-IMAGE TABLE (bắt buộc)
| img | ocr_conf | digits | ops | eq_count | lines_total | lines_used | valid_eq | parse_rate | cons_pass | cons_fail_critical | grid | ink | decision_A | decision_B | reasons |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| IMG_001.jpg | <0.000> | <0> | <0> | <0> | <0> | <0> | <0> | <0.00> | <0.00> | <0> | <-> | <-> | <PASS_SOFT_A/…> | <PASS_SOFT_B/…/SKIP_B> | <comma reasons> |
| IMG_002.jpg | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

**Allowed `decision_A`:** `PASS_HARD_A`, `PASS_SOFT_A`, `FAIL_A`  
**Allowed `decision_B`:** `PASS_HARD_B`, `PASS_SOFT_B`, `FAIL_B`, `SKIP_B`

**Allowed `reasons` tokens (gợi ý, có thể thêm):**
- `CONF_LOW` (ocr_conf below threshold)
- `DIGITS_TOO_FEW`
- `OPS_TOO_FEW`
- `EQ_TOO_FEW`
- `PARSE_ZERO`
- `PARSE_RATE_LOW`
- `CONSISTENCY_LOW`
- `CRITICAL_FAIL`
- `DENSE_SUSPECT`
- `INK_LOW`
- `SEGMENT_BAD`

---

## 5) EVIDENCE (bắt buộc có)
### 5.1. Example parsed equations (top 5)
For each example:
- raw_line: `<text>`
- parsed: `<a> <op> <b> = <c>`
- computed: `<a op b> = <value>`
- rhs: `<c>`
- pass: `<True/False>`

### 5.2. Attachments / debug artifacts
- debug_folder: `<path>`
- key_images:
  - `<01_gray.png>`
  - `<03_grid_mask.png>`
  - `<05_bin_ocr.png>`
  - `<line_*.png>`
- logs: `<path to json>`

---

## 6) CONCLUSION (chỉ được nói dựa trên số)
- DoD-A conclusion: `<PASS/FAIL>` with counts and why
- DoD-B conclusion: `<PASS/FAIL>` with counts and why
- Next action:
  - `<route dense to 4V10 / improve parse / recapture rules / etc>`

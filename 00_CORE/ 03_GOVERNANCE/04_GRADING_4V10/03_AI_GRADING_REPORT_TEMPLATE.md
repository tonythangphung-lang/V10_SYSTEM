# AI_GRADING_REPORT_TEMPLATE (v1.1 – agent language)
> GV đọc 30 giây biết AI đúng/sai.

## 1) Tóm tắt nhanh
- **Status:** PASS / REVIEW / HUMANFLAG
- **Điểm:** x.xx / 10 (bội số 0.125)
- **Bài:** <tên HS> | <lớp> | <ngày>

## 2) Bảng trừ điểm (Evidence-first)
| # | rule_id | mô tả lỗi | evidence_ref | mức trừ | gợi ý sửa |
|---|--------|-----------|--------------|--------|----------|
| 1 | C2.3   | Thiếu điều kiện ... | p1 \| ... | -0.25 | ... |
| 2 | C1.1   | Thiếu hình vẽ | p1 \| ... | -0.5 | ... |

## 3) Fairness notes (chống trừ oan)
- (1) Vì sao **không trừ thêm**: ...
- (2) Vì sao **không trừ oan**: ...

## 4) Unreadable / HumanFlag notes (nếu có)
- đoạn không đọc được: ...
- cần GV xác nhận: ...

## 5) Log kỹ thuật (để Casebook)
- agent_versions: TUỆ=v..; TÂM=v..; MINH=v..; CHÍNH=v..
- prompt_version: ...
- ruleset_version: ...

# PHASE01_COST_OPTIMIZATION_V6.md

(Cải tiến hành vi – fail-safe – chuẩn hóa biến mờ; độ dài tăng tối thiểu)

0. MỤC TIÊU V6 (KHÔNG ĐỔI)

Giữ mục tiêu V5; bổ sung chốt “khi nào KHÔNG nên chấm” để tránh sai đạo đức & tranh chấp.

1. FAIL-SAFE TRẠNG THÁI (BỔ SUNG – BẮT BUỘC)
1.1. Trạng thái mới (không phải module mới)
{
  "judgement_state": "OK | UNCERTAIN | REJECT"
}


OK: đủ tin cậy để chấm.

UNCERTAIN: có kết quả nhưng độ tin cậy không đủ → không trả điểm, chuyển human_review.

REJECT: ảnh/bài không đủ điều kiện chấm (Task00).

1.2. Quy tắc kích hoạt
{
  "fail_safe_rules": {
    "set_REJECT_if": ["task00_fail"],
    "set_UNCERTAIN_if": [
      "timeout_flag=true",
      "ocr_low_conf=true AND math_density>0.40",
      "pattern_deviation>0.35"
    ]
  }
}


Nguyên tắc đạo đức: UNCERTAIN/REJECT → không trả điểm.

2. CHUẨN HÓA error_suspected (KHÓA NGHĨA)
{
  "error_suspected": {
    "ocr_conf_drop": "<0.80",
    "pattern_deviation": ">0.25",
    "known_trap_hit": true,
    "geometry_present": true
  }
}


error_suspected = OR của các điều kiện trên.

Dùng duy nhất cho: trigger reasoning, logging, mode switch.

3. PATTERN DEVIATION – NEO CALIBRATION (NGẮN)

0.25: lệch hình thức (dấu, thứ tự) – có thể sửa bằng reasoning.

0.35: lệch cấu trúc – đủ để UNCERTAIN.

Neo này không thay đổi thuật toán, chỉ giải thích để dùng nhất quán.

4. SKIP REASONING – BỔ SUNG CHỐT SƯ PHẠM

Giữ rule V5. Thêm:

{
  "didactic_guard": {
    "correct_answer_but_bad_steps": "return OK with warning_flag=true",
    "warning_flag": "STEP_QUALITY"
  }
}


Đúng đáp án nhưng lập luận kém → OK + cảnh báo, không silent pass.

5. KPI ĐẠO ĐỨC (THÊM – KHÔNG TĂNG CHI PHÍ)
KPI	Target
UNCERTAIN Rate	1–3%
REJECT Accuracy (Task00)	≥ 92%
Warning Rate (STEP_QUALITY)	Theo lớp/bài

Đo trên test kit sẵn có, không yêu cầu tài nguyên mới.

6. LOGGING TỐI THIỂU BẢO VỆ TRANH CHẤP

Bắt buộc log (dù CHEAP):

{
  "mandatory_log": ["judgement_state", "error_code", "timeout_flag", "warning_flag"]
}


Không log full reasoning nếu không cần.

7. AUTO MODE SWITCH – HYSTERESIS NHẸ
{
  "mode_hysteresis": {
    "window": 50,
    "cooldown": 20
  }
}


Tránh nhảy mode liên tục; không ảnh hưởng cost đáng kể.

8. OUTPUT JSON – BỔ SUNG NHẸ
{
  "judgement_state": "OK | UNCERTAIN | REJECT",
  "warning_flag": "STEP_QUALITY | null"
}


UNCERTAIN/REJECT → không có score.

9. CHECKLIST V6 (THAY THẾ V5)

Implement judgement_state.

Chuẩn hóa error_suspected.

Áp dụng neo pattern_deviation.

Bật didactic_guard.

Log tối thiểu bắt buộc.

Hysteresis mode-switch.

KPI đạo đức ON.

10. KẾT LUẬN

V6 không làm hệ phình, không phá Zero Cost.
V6 khóa “khi nào không nên chấm”, giúp:

đúng toán,

đúng đạo đức,

đỡ rủi ro triển khai.

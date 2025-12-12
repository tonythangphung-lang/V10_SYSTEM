PHASE01_COST_OPTIMIZATION_V6.1.md

V6 (Trí Tâm 15) – XUYÊN PHÁ BÓNG TỐI THỰC CHIẾN, GIỮ ZERO COST

0. MỤC TIÊU

Giữ mục tiêu V5: tối ưu cost/ảnh, không hi sinh đúng-sai toán học, không phình pipeline. 

13_PHASE01_COST_OPTIMIZATION_V5…


V6 bổ sung: biến “dữ liệu bẩn / ký hiệu sai / nhảy bước / trộn hình-đại số” thành tín hiệu rẻ + hành vi nhất quán để tăng tỷ lệ thắng case khó mà không tăng chi phí ngầm.

1. PHẠM VI & RÀNG BUỘC

Áp dụng duy nhất Phase01; không mở rộng sang UI, scale, training, OCR engine đầy đủ, phase mới. 

PHASE01_CONSTRAINTS_SUMMARY

2. DARKNESS RADAR (6 CỜ TỐI – RẺ)
2.1. Output flags
{
  "dark_signals": {
    "symbol_risk": false,
    "sign_flip_risk": false,
    "step_jump_risk": false,
    "structure_conflict": false,
    "geometry_mix_risk": false,
    "unit_context_risk": false
  }
}

2.2. Định nghĩa đo được

symbol_risk: token/keyword thuộc {∈, Δ, ∠, ⊥, ∥, √, ≥, ≤, ≠, ⇒, ↔, π, θ} hoặc keyword hình học (“tam giác”, “góc”, “đồng dạng”, …).

sign_flip_risk: có “(-”, “-(-”, nhiều dấu “-”, ngoặc, “trừ số âm/đổi dấu”.

step_jump_risk: lời giải nhiều dòng nhưng thiếu phép biến đổi hợp lệ giữa hai dòng.

structure_conflict: đề dạng “tính” nhưng lời giải dạng “chứng minh” (hoặc ngược), hoặc đề hình mà lời giải đại số thiếu liên kết.

geometry_mix_risk: keyword hình + phép biến đổi đại số đồng thời.

unit_context_risk: có đơn vị/điều kiện (°C, m, phút, %, …) nhưng đáp án/biến đổi không phản ánh logic đơn vị.

3. INVARIANT CHECK (3 BẤT BIẾN TOÁN HỌC – RẺ)
{
  "math_invariants": {
    "operator_consistency": true,
    "sign_consistency": true,
    "equivalence_step": true
  }
}


Kết luận:

{ "invariant_fail": true | false }

4. SYMBOL REPAIR (ZERO COST, KHÔNG OCR ENGINE)

Chỉ bật khi symbol_risk=true (hoặc geometry_present=true).

{
  "symbol_repair_map": {
    "∈": ["e","€","c"],
    "Δ": ["A","D","△"],
    "∥": ["//","11"],
    "⊥": ["T","_|_"],
    "√": ["v","V"],
    "≥": [">="],
    "≤": ["<="],
    "≠": ["=/="],
    "⇒": ["=>"],
    "↔": ["<=>"]
  }
}

5. AI OCR TRIGGER (GIỮ V5)

Giữ đúng rule V5 (Paddle default; AI OCR chỉ khi conf thấp + (math_density cao hoặc có hình)). 

13_PHASE01_COST_OPTIMIZATION_V5…

{
  "ocr_ai_trigger": {
    "paddle_confidence_avg": "< 0.80",
    "math_density": "> 0.40",
    "geometry_present": true
  }
}

6. ERROR SUSPECTED (KHÓA CÔNG THỨC – KHÔNG MƠ HỒ)
{
  "error_suspected": "(paddle_conf_avg<0.80) OR (pattern_deviation>0.25) OR (invariant_fail=true) OR (any_dark_signal=true) OR (is_geometry=true)"
}

7. REASONING GATE (XUYÊN PHÁ: SKIP CHỈ KHI SÁNG)
7.1. Trigger FULL reasoning
{
  "trigger_full_reasoning_if": {
    "is_geometry": true,
    "invariant_fail": true,
    "symbol_risk": true,
    "structure_conflict": true,
    "pattern_deviation": "> 0.25"
  }
}

7.2. Skip reasoning (chỉ khi “SÁNG tuyệt đối”)
{
  "skip_reasoning_if": {
    "arithmetic_simple": true,
    "pattern_match": true,
    "invariant_fail": false,
    "any_dark_signal": false,
    "is_geometry": false
  }
}

8. MODE SWITCH + BUDGET (GIỮ V5, THÊM HYSTERESIS NHẸ)

Giữ precedence V5. 

13_PHASE01_COST_OPTIMIZATION_V5…


Giữ token/time cap & timeout handling V5. 

13_PHASE01_COST_OPTIMIZATION_V5…

Bổ sung hysteresis:

{
  "mode_hysteresis": {
    "window": 50,
    "cooldown": 20
  }
}

9. OUTPUT JSON (THÊM TỐI THIỂU, TĂNG GIẢI TRÌNH)

Giữ profile MINIMAL/COMPACT/FULL theo V5. 

13_PHASE01_COST_OPTIMIZATION_V5…

9.1. Thêm 2 field:
{
  "dark_flags": ["symbol_risk","invariant_fail","structure_conflict"],
  "confidence_tier": "HIGH | MED | LOW"
}

9.2. Fail-safe đạo đức:
{
  "judgement_state": "OK | UNCERTAIN | REJECT"
}


REJECT: Task00 fail → không chấm.

UNCERTAIN: timeout hoặc confidence LOW → không trả điểm; human_review=true.

OK: đủ tin cậy.

10. TEST KIT “BÓNG TỐI” (BẮT BUỘC)

Bổ sung 30 case:

10 sign_flip_risk

8 symbol_risk

6 step_jump/structure_conflict

6 geometry_mix_risk

Pass condition (PRO): LOW tier < 6% (nếu vượt → phải tăng full reasoning/AI OCR theo rule, không được “skip để rẻ”).

11. PSEUDO-CODE END-TO-END (CẦM LÀ TRIỂN KHAI)
def phase01_run(image, user_segment="NORMAL", load_peak=False):
    meta = measure_image_quality(image)
    paddle = paddle_ocr(image)
    conf_avg = avg_conf(paddle.tokens)
    math_density = calc_math_density(paddle.tokens)
    geo = detect_geometry(paddle.tokens)

    dark = darkness_radar(paddle.tokens, meta)
    any_dark = any(dark.values())

    if task00_fail(meta, paddle.tokens, conf_avg):
        return out_reject(trace(), mode="PRO", dark=dark, tier="LOW")

    tokens = repair_symbols(paddle.tokens) if dark["symbol_risk"] else paddle.tokens

    use_ai_ocr = (conf_avg < 0.80) and (math_density > 0.40 or geo)
    if use_ai_ocr:
        tokens = ai_ocr_v10(image)

    inv_fail = invariant_check(tokens, dark)

    error_sus = (conf_avg < 0.80) or (pattern_dev(tokens) > 0.25) or inv_fail or any_dark or geo

    mode = decide_mode(user_segment, meta, load_peak, trailing_error_rate(), hysteresis=(50,20))

    can_skip = is_arithmetic_simple(tokens) and pattern_match(tokens) and (not inv_fail) and (not any_dark) and (not geo)
    if can_skip:
        ans, score, err = fast_grade(tokens)
        return out_ok_minimal(trace(), mode, ans, score, err, dark, tier="HIGH")

    budget = (480,380) if mode != "FULL" else (650,600)
    full = inv_fail or dark["symbol_risk"] or dark["structure_conflict"] or geo
    ans, score, err, rs = reason_grade(tokens, budget, full=full)

    tier = confidence_tier(conf_avg, inv_fail, dark, geo)

    if rs.timeout or tier == "LOW":
        return out_uncertain(trace(), mode, err, dark, tier, rs.compact_summary)

    warn = "STEP_QUALITY" if rs.correct_but_bad_steps else None
    return out_ok_compact(trace(), mode, ans, score, err, dark, tier, rs.summary, warn)

12. CHECKLIST TRIỂN KHAI

Implement darkness_radar() (6 flags)

Implement invariant_check() (3 invariants)

Implement repair_symbols() theo map (chỉ khi symbol_risk)

Khóa error_suspected

Skip chỉ khi “SÁNG tuyệt đối”

Full reasoning khi inv_fail/symbol/structure/geometry

Output thêm dark_flags, confidence_tier, judgement_state

Test kit bóng tối 30 case + đo LOW tier

(END FILE V6)

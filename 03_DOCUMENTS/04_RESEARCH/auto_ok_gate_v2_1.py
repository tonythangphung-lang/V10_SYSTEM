import json
import re
from pathlib import Path

# ===============================
# Helpers
# ===============================

MATH_EXPR_REGEX = re.compile(
    r"""
    ^\s*
    ([a-zA-ZÀ-ỹ\s]+:)?      # prefix chữ (Giải phương trình:, Cho x..., ...)
    \s*
    (?P<expr>
        [0-9xX\+\-\*\^\=\(\)\s\.]+
    )
    \s*$
    """,
    re.VERBOSE
)

def extract_math_expression(text: str):
    """
    Tách phần biểu thức toán phía sau dấu :
    """
    if ":" in text:
        return text.split(":", 1)[1].strip()
    return text.strip()

def math_complexity_ok(expr: str):
    """
    Đánh giá độ khó toán học (cấp 2)
    """
    expr = expr.lower()

    # loại ngay các ký hiệu nâng cao
    forbidden = ["sqrt", "∫", "log", "ln", "sin", "cos", "tan"]
    if any(f in expr for f in forbidden):
        return False, "ADVANCED_MATH"

    # chỉ cho 1 biến x
    variables = set(re.findall(r"[a-z]", expr))
    variables.discard("x")
    if variables:
        return False, "MULTI_VARIABLE"

    # bậc tối đa 2
    if re.search(r"\^3|\^4|\^5", expr):
        return False, "HIGH_DEGREE"

    # số hạng không quá nhiều
    terms = re.split(r"[=\+\-]", expr)
    if len(terms) > 8:
        return False, "TOO_MANY_TERMS"

    return True, "OK"

# ===============================
# MAIN GATE
# ===============================

def auto_ok_gate_v2_1(
    ocr_result: dict,
    radar: dict,
    invariants: dict,
    pattern_library_path: str = None,
):
    """
    AUTO OK GATE V2.1
    - line-level
    - cho phép chữ + biến x
    - đánh giá độ khó toán học
    """

    lines = ocr_result.get("lines", [])
    if not lines:
        return {
            "pass": False,
            "reason": "NO_LINES"
        }

    ok_lines = []
    checked = []

    for idx, line in enumerate(lines):
        text = line.get("text", "").strip()
        conf = line.get("conf", 0)

        if conf < 0.85:
            continue

        m = MATH_EXPR_REGEX.match(text)
        if not m:
            continue

        expr = extract_math_expression(text)
        is_ok, why = math_complexity_ok(expr)

        checked.append({
            "line": idx + 1,
            "text": text,
            "expr": expr,
            "conf": conf,
            "ok": is_ok,
            "why": why
        })

        if is_ok:
            ok_lines.append(text)

    total = len(checked)
    ok_count = len(ok_lines)
    ratio = ok_count / total if total else 0.0

    # ===== QUY TẮC PASS =====
    if ok_count >= 1 and ratio >= 0.4:
        return {
            "pass": True,
            "reason": "LINE_LEVEL_MATH_OK",
            "lines_total": total,
            "lines_ok": ok_count,
            "ok_ratio": round(ratio, 2),
            "checked": checked
        }

    return {
        "pass": False,
        "reason": "INSUFFICIENT_OK_LINES",
        "lines_total": total,
        "lines_ok": ok_count,
        "ok_ratio": round(ratio, 2),
        "checked": checked
    }

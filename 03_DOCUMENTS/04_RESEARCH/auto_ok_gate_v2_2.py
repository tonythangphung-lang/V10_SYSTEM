import re
import json
from pathlib import Path

# ===============================
# LINE CLASSIFICATION
# ===============================

def classify_line(text: str):
    t = text.lower().strip()

    if t.startswith(("giải", "cho", "xét")):
        return "TITLE"

    if re.search(r"x\s*=", t):
        return "ANSWER"

    if "=" in t and re.search(r"[a-zA-Z]", t):
        return "MATH"

    return "TEXT"


# ===============================
# MAIN AUTO OK GATE V2.2
# ===============================

def auto_ok_gate_v2_2(
    ocr_result,
    radar=None,
    invariants=None,
    min_ok_lines=2,
    min_ok_ratio=0.6,
):
    lines = ocr_result.get("lines", [])

    checked = []
    ok_lines = 0
    math_lines = 0
    answer_lines = 0

    for idx, line in enumerate(lines, start=1):
        text = line.get("text", "").strip()
        conf = line.get("conf", 0.0)

        role = classify_line(text)
        ok = False
        why = ""

        if role == "TITLE":
            ok = False
            why = "TITLE_IGNORED"

        elif role in ("MATH", "ANSWER"):
            if conf >= 0.7:
                ok = True
                why = "OK"
                ok_lines += 1
                if role == "MATH":
                    math_lines += 1
                if role == "ANSWER":
                    answer_lines += 1
            else:
                ok = False
                why = "LOW_CONF"

        else:
            ok = False
            why = "NON_MATH_TEXT"

        checked.append({
            "line": idx,
            "text": text,
            "role": role,
            "conf": conf,
            "ok": ok,
            "why": why
        })

    lines_total = len(lines)
    ok_ratio = ok_lines / lines_total if lines_total else 0.0

    # ===== FINAL DECISION =====
    pass_auto = (
        ok_lines >= min_ok_lines
        and ok_ratio >= min_ok_ratio
        and math_lines >= 1
    )

    reason = (
        "AUTO_OK_GATE_V2.2_PASS"
        if pass_auto
        else "INSUFFICIENT_VALID_LINES"
    )

    return {
        "pass": pass_auto,
        "reason": reason,
        "lines_total": lines_total,
        "lines_ok": ok_lines,
        "math_lines": math_lines,
        "answer_lines": answer_lines,
        "ok_ratio": round(ok_ratio, 2),
        "checked": checked
    }

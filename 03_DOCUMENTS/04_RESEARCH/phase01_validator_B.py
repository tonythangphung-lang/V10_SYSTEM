# phase01_validator_B.py
# Validator TẦNG B — PHASE01
# Anti-cheat math validator (parse + consistency)
# Python >= 3.8

import re
import ast
import json
from typing import Dict, Any, List, Optional

# =========================
# CONFIG — DoD TẦNG B
# =========================
PASS_HARD_EQ = 3
PASS_SOFT_EQ = 1

# =========================
# SAFE MATH PARSER
# =========================
_ALLOWED_BINOPS = (ast.Add, ast.Sub)
_ALLOWED_UNARY = (ast.UAdd, ast.USub)

def safe_eval(expr: str) -> Optional[int]:
    """
    Safe evaluator for integer expressions with +, -, parentheses.
    Returns int or None if invalid.
    """
    try:
        node = ast.parse(expr, mode="eval")
    except Exception:
        return None

    def _eval(n):
        if isinstance(n, ast.Expression):
            return _eval(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return int(n.value)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, _ALLOWED_UNARY):
            v = _eval(n.operand)
            return None if v is None else (+v if isinstance(n.op, ast.UAdd) else -v)
        if isinstance(n, ast.BinOp) and isinstance(n.op, _ALLOWED_BINOPS):
            a = _eval(n.left)
            b = _eval(n.right)
            if a is None or b is None:
                return None
            return a + b if isinstance(n.op, ast.Add) else a - b
        return None

    return _eval(node)

# =========================
# EQUATION PARSER
# =========================
EQ_PATTERN = re.compile(r"([0-9\-\+\(\)\s]+)\s*=\s*([0-9\-\+\(\)\s]+)")

def parse_equations(text: str) -> Dict[str, Any]:
    """
    Parse equations from OCR text.
    Check consistency LHS == RHS.
    """
    if not text or not isinstance(text, str):
        return {
            "equations_total": 0,
            "valid_equations": 0,
            "parse_rate": 0.0,
            "inconsistent": False,
            "equations": []
        }

    # normalize OCR noise
    t = (
        text.replace("—", "-")
            .replace("–", "-")
            .replace("−", "-")
    )

    matches = EQ_PATTERN.findall(t)
    total = len(matches)
    valid = 0
    inconsistent = False
    details = []

    for lhs, rhs in matches:
        lhs = lhs.strip()
        rhs = rhs.strip()

        # reject illegal characters
        if re.search(r"[^0-9\+\-\(\)\s]", lhs) or re.search(r"[^0-9\+\-\(\)\s]", rhs):
            details.append({"lhs": lhs, "rhs": rhs, "ok": False, "reason": "bad_chars"})
            continue

        lv = safe_eval(lhs)
        rv = safe_eval(rhs)

        if lv is None or rv is None:
            details.append({"lhs": lhs, "rhs": rhs, "ok": False, "reason": "parse_fail"})
            continue

        if lv != rv:
            inconsistent = True
            details.append({
                "lhs": lhs,
                "rhs": rhs,
                "ok": False,
                "reason": f"inconsistent ({lv}!={rv})"
            })
            continue

        valid += 1
        details.append({"lhs": lhs, "rhs": rhs, "ok": True})

    parse_rate = valid / max(1, total)

    return {
        "equations_total": total,
        "valid_equations": valid,
        "parse_rate": round(parse_rate, 3),
        "inconsistent": inconsistent,
        "equations": details
    }

# =========================
# DECISION — TẦNG B
# =========================
def decide_B(record_A: Dict[str, Any]) -> Dict[str, Any]:
    """
    record_A: output 1 ảnh từ TẦNG A (V7)
    """
    decision_A = record_A.get("decision")

    # Nếu TẦNG A đã fail → skip
    if decision_A not in ("PASS_SOFT", "PASS_HARD"):
        return {
            "decision_B": "SKIP_B",
            "reason": "FAIL_A",
            "validator": {}
        }

    text = record_A.get("ocr_text", "")
    parse = parse_equations(text)

    # Anti-cheat: chỉ cần 1 phương trình sai → FAIL
    if parse["inconsistent"]:
        return {
            "decision_B": "FAIL_B",
            "reason": "CONSISTENCY_FAIL",
            "validator": parse
        }

    ve = parse["valid_equations"]

    if ve >= PASS_HARD_EQ:
        return {
            "decision_B": "PASS_HARD_B",
            "reason": "ENOUGH_VALID_EQUATIONS",
            "validator": parse
        }

    if ve >= PASS_SOFT_EQ:
        return {
            "decision_B": "PASS_SOFT_B",
            "reason": "MIN_VALID_EQUATIONS",
            "validator": parse
        }

    return {
        "decision_B": "FAIL_B",
        "reason": "NO_VALID_EQUATION",
        "validator": parse
    }

# =========================
# BATCH RUNNER
# =========================
def run_validator(
    input_json: str,
    output_json: str
) -> None:
    """
    input_json : kmd_v7_summary.json
    output_json: kmd_v7_summary_B.json
    """
    with open(input_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    best_by_image = data.get("best_by_image", {})
    out = {}

    stats = {
        "PASS_HARD_B": 0,
        "PASS_SOFT_B": 0,
        "FAIL_B": 0,
        "SKIP_B": 0
    }

    for img, rec in best_by_image.items():
        resB = decide_B(rec)
        out[img] = {
            **rec,
            **resB
        }
        stats[resB["decision_B"]] += 1

    report = {
        "version": "PHASE01_VALIDATOR_B",
        "stats": stats,
        "results": out
    }

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print("Validator B done.")
    print("Stats:", stats)
    print("Wrote:", output_json)

# =========================
# CLI
# =========================
if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_json", required=True, help="kmd_v7_summary.json")
    ap.add_argument("--out_json", required=True, help="kmd_v7_summary_B.json")
    args = ap.parse_args()

    run_validator(args.in_json, args.out_json)

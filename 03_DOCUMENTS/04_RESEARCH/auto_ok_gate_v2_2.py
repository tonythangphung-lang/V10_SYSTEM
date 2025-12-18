"""
AUTO_OK_GATE v2.2 (Debug + Schema-robust)
Goal:
- Fix the "NO_LINES" trap by accepting normalized OCR input: {"lines":[{text,conf}]}
- Conservative: only returns pass=True when it can VERIFY many simple arithmetic lines.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


# ---- Tunables (safe defaults) ----
TH_OCR_LINE_CONF = 0.70
MIN_VALID_LINES = 5          # must detect at least this many math-like lines
MIN_OK_LINES = 5             # must verify at least this many lines
MIN_OK_RATIO = 0.90          # ok_lines / valid_lines


# Accept forms like:
#  (-5) + (-3) = -8
#  6 - (-3) = 9
#  -10 + 4 = -6
MATH_LINE_REGEX = re.compile(
    r"""
    ^\s*
    (?P<lhs>[-\d\(\)\s\+\-]+)
    \s*=\s*
    (?P<rhs>-?\d+)
    \s*$
    """,
    re.VERBOSE,
)

# Quick filter: at least one digit (then we also require "=" later)
MATH_LIKE_FILTER = re.compile(r"\d")


def _normalize_minus(text: str) -> str:
    return (
        text.replace("−", "-")
            .replace("–", "-")
            .replace("—", "-")
            .replace("﹣", "-")
            .replace("－", "-")
    )


def _strip_prefix(text: str) -> str:
    # remove leading labels like "1)" "1." "TH1" "TH2" "Bài"
    t = text.strip()
    t = re.sub(r"^\s*(TH\d+|BÀI\s*\d+|Bai\s*\d+)\s*[:\-]?\s*", "", t, flags=re.IGNORECASE)
    t = re.sub(r"^\s*\d+\s*[\)\.\:]\s*", "", t)
    return t.strip()


def _safe_eval_int_expr(expr: str) -> Optional[int]:
    """
    Evaluate integer arithmetic with +, -, parentheses only.
    Returns int or None if invalid.
    """
    s = expr.replace(" ", "")
    if not s:
        return None
    if re.search(r"[^0-9\+\-\(\)]", s):
        return None

    # Tokenize
    tokens: List[str] = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch.isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            tokens.append(s[i:j])
            i = j
        else:
            tokens.append(ch)
            i += 1

    idx = 0

    def parse_factor() -> Optional[int]:
        nonlocal idx
        if idx >= len(tokens):
            return None
        tok = tokens[idx]

        if tok == "+":
            idx += 1
            return parse_factor()
        if tok == "-":
            idx += 1
            val = parse_factor()
            return None if val is None else -val

        if tok == "(":
            idx += 1
            val = parse_expr()
            if idx >= len(tokens) or tokens[idx] != ")":
                return None
            idx += 1
            return val

        if tok.isdigit():
            idx += 1
            return int(tok)

        return None

    def parse_expr() -> Optional[int]:
        nonlocal idx
        left = parse_factor()
        if left is None:
            return None
        while idx < len(tokens) and tokens[idx] in ("+", "-"):
            op = tokens[idx]
            idx += 1
            right = parse_factor()
            if right is None:
                return None
            left = left + right if op == "+" else left - right
        return left

    result = parse_expr()
    if result is None:
        return None
    if idx != len(tokens):
        return None
    return result


@dataclass
class LineCheck:
    raw: str
    norm: str
    conf: float
    is_math_like: bool
    parsed_lhs: Optional[str] = None
    parsed_rhs: Optional[int] = None
    computed: Optional[int] = None
    ok: bool = False
    reason_code: str = ""


def auto_ok_gate_v2_2(ocr_norm: Dict[str, Any]) -> Dict[str, Any]:
    """
    Input expected:
      ocr_norm = {"lines":[{"text": "...", "conf": 0.xx}, ...], "raw": ...}
    """
    lines = ocr_norm.get("lines", [])
    if not isinstance(lines, list) or len(lines) == 0:
        return {
            "pass": False,
            "reason": "NO_LINES",
            "reason_code": "UNCERTAIN_OCR_NO_LINES",
            "lines_total": 0,
            "lines_valid": 0,
            "lines_ok": 0,
            "ok_ratio": 0.0,
            "checked": [],
        }

    checked: List[Dict[str, Any]] = []
    valid = 0
    ok_count = 0

    for item in lines:
        if isinstance(item, str):
            text = item
            conf = 0.8
        else:
            text = str(item.get("text", ""))
            conf = float(item.get("conf", item.get("confidence", 0.8)))

        raw = text
        text = _strip_prefix(_normalize_minus(text))

        if not text:
            continue

        # skip obvious headers
        if re.fullmatch(r"(TH\d+|BÀI\s*\d+|BAI\s*\d+)", text, flags=re.IGNORECASE):
            continue

        is_math_like = bool(MATH_LIKE_FILTER.search(text)) and ("=" in text)
        lc = LineCheck(raw=raw, norm=text, conf=conf, is_math_like=is_math_like)

        if conf < TH_OCR_LINE_CONF:
            lc.reason_code = "LINE_LOW_CONF"
            checked.append(lc.__dict__)
            continue

        if not is_math_like:
            lc.reason_code = "LINE_NOT_MATH"
            checked.append(lc.__dict__)
            continue

        m = MATH_LINE_REGEX.match(text)
        if not m:
            lc.reason_code = "LINE_REGEX_FAIL"
            checked.append(lc.__dict__)
            valid += 1
            continue

        lhs = m.group("lhs").strip()
        rhs = int(m.group("rhs"))
        lc.parsed_lhs = lhs
        lc.parsed_rhs = rhs

        computed = _safe_eval_int_expr(lhs)
        lc.computed = computed
        valid += 1

        if computed is None:
            lc.reason_code = "LINE_PARSE_FAIL"
            checked.append(lc.__dict__)
            continue

        if computed == rhs:
            lc.ok = True
            lc.reason_code = "LINE_VERIFIED_OK"
            ok_count += 1
        else:
            lc.ok = False
            lc.reason_code = "LINE_VERIFY_MISMATCH"

        checked.append(lc.__dict__)

    ok_ratio = (ok_count / valid) if valid > 0 else 0.0

    if valid >= MIN_VALID_LINES and ok_count >= MIN_OK_LINES and ok_ratio >= MIN_OK_RATIO:
        return {
            "pass": True,
            "reason": "LINE_LEVEL_MATH_OK",
            "reason_code": "OK_AUTO_OK_GATE",
            "lines_total": len(lines),
            "lines_valid": valid,
            "lines_ok": ok_count,
            "ok_ratio": round(ok_ratio, 2),
            "checked": checked,
        }

    if valid < MIN_VALID_LINES:
        reason = "TOO_FEW_VALID_LINES"
        reason_code = "UNCERTAIN_TOO_FEW_VALID_LINES"
    elif ok_count < MIN_OK_LINES:
        reason = "TOO_FEW_OK_LINES"
        reason_code = "UNCERTAIN_TOO_FEW_OK_LINES"
    else:
        reason = "INSUFFICIENT_OK_RATIO"
        reason_code = "UNCERTAIN_INSUFFICIENT_OK_RATIO"

    return {
        "pass": False,
        "reason": reason,
        "reason_code": reason_code,
        "lines_total": len(lines),
        "lines_valid": valid,
        "lines_ok": ok_count,
        "ok_ratio": round(ok_ratio, 2),
        "checked": checked,
    }

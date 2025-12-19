# auto_ok_gate_v2_2.py
import re
from typing import Dict, Any, List, Tuple

# Line patterns
RE_ENUM = re.compile(r"(?:(?<=\s)|^)(?=\d{1,3}\))")      # split BEFORE "12)" when preceded by space or start
RE_SECTION = re.compile(r"(?:(?<=\s)|^)(?=\d{1,3}\.)")   # split BEFORE "3." section headers
RE_TH = re.compile(r"^\s*TH\d+\s*$", re.IGNORECASE)

# Math validity (lightweight)
RE_HAS_MATH = re.compile(r"[0-9xX\+\-\=\(\)]")
RE_ALLOWED = re.compile(r"^[0-9xX\+\-\=\(\)\s\.]+$")

def _safe_float(x, default=0.0) -> float:
    try:
        return float(x)
    except Exception:
        return default

def _extract_text(ocr_result: Dict[str, Any]) -> str:
    if not isinstance(ocr_result, dict):
        return ""
    # Common keys we saw: text, lines, raw_text
    if isinstance(ocr_result.get("text"), str):
        return ocr_result["text"]
    if isinstance(ocr_result.get("raw_text"), str):
        return ocr_result["raw_text"]
    # If lines is already list[str], join
    lines = ocr_result.get("lines")
    if isinstance(lines, list):
        # lines could be list[str] or list[dict]
        if all(isinstance(x, str) for x in lines):
            return "\n".join(lines)
        if all(isinstance(x, dict) for x in lines):
            return "\n".join(str(x.get("text", "")).strip() for x in lines if str(x.get("text", "")).strip())
    return ""

def _explode_to_lines(text: str) -> List[str]:
    if not text:
        return []

    t = text.replace("\r\n", "\n").replace("\r", "\n")
    # If OCR already has newlines, keep them first
    raw_lines = [ln.strip() for ln in t.split("\n") if ln.strip()]

    # If everything is still one chunk, we force split by enumerations and section headers
    if len(raw_lines) <= 1:
        t2 = t

        # Insert newline before "TH1", "TH2" like headers when surrounded by spaces
        t2 = re.sub(r"\s+(?=TH\d+\b)", "\n", t2, flags=re.IGNORECASE)

        # Insert newline before "12)" occurrences
        t2 = RE_ENUM.sub("\n", t2)
        # Insert newline before "3." occurrences (section header)
        t2 = RE_SECTION.sub("\n", t2)

        raw_lines = [ln.strip() for ln in t2.split("\n") if ln.strip()]

    # Post-clean: remove pure headers, keep them but not as math lines (we keep for debug)
    return raw_lines

def _normalize_line(line: str) -> str:
    # normalize unicode minus variants etc.
    if not line:
        return ""
    s = line
    # common OCR minus variants
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    # normalize multiple spaces
    s = re.sub(r"\s+", " ", s).strip()
    return s

def _strip_prefix(line: str) -> str:
    """
    Remove leading labels like "1)", "2.", "Giải:", etc to isolate math-ish segment.
    """
    s = line.strip()
    # remove TH header remains as empty marker
    if RE_TH.match(s):
        return ""
    # remove leading enumeration "12)" or "3."
    s = re.sub(r"^\s*\d{1,3}[\)\.]\s*", "", s)
    # remove Vietnamese text prefix before math if any: "Giải phương trình:"...
    # keep only after ":" if exists and RHS looks mathy
    if ":" in s:
        parts = s.split(":", 1)
        rhs = parts[1].strip()
        if RE_HAS_MATH.search(rhs):
            s = rhs
    return s.strip()

def _is_valid_math_line(line: str) -> Tuple[bool, str]:
    """
    Very cheap validation: has math chars and only allowed charset.
    """
    expr = _strip_prefix(line)
    if not expr:
        return False, "EMPTY_OR_HEADER"

    if not RE_HAS_MATH.search(expr):
        return False, "NO_MATH_CHARS"

    # must contain at least one operator or '='
    if all(op not in expr for op in ["+", "-", "=", "x", "X"]):
        return False, "NO_OPERATOR"

    # allowed charset
    if not RE_ALLOWED.match(expr):
        return False, "ILLEGAL_CHARS"

    # sanity: avoid too long garbage
    if len(expr) > 80:
        return False, "TOO_LONG"

    return True, "OK"

def auto_ok_gate_v2_2(
    ocr_result: Dict[str, Any],
    radar: Dict[str, Any] = None,
    invariants: Dict[str, Any] = None,
    *,
    min_valid_lines: int = 3,
    min_ok_lines: int = 2,
    min_ok_ratio: float = 0.4,
) -> Dict[str, Any]:
    """
    AUTO_OK_GATE v2.2 (fix nghẽn hiện tại)
    - Explode OCR text -> multi-lines
    - Validate each line quickly
    - PASS if enough ok lines + ok ratio
    """

    text = _extract_text(ocr_result)
    raw_lines = _explode_to_lines(text)
    norm_lines = [_normalize_line(x) for x in raw_lines if _normalize_line(x)]

    checked = []
    valid_lines = 0
    ok_lines = 0

    for ln in norm_lines:
        is_ok, why = _is_valid_math_line(ln)
        checked.append({"text": ln, "ok": is_ok, "why": why})
        if why not in ("EMPTY_OR_HEADER",):
            valid_lines += 1
        if is_ok:
            ok_lines += 1

    if valid_lines < min_valid_lines:
        return {
            "pass": False,
            "reason": "INSUFFICIENT_VALID_LINES",
            "lines_total": len(norm_lines),
            "lines_valid": valid_lines,
            "lines_ok": ok_lines,
            "ok_ratio": round((ok_lines / max(valid_lines, 1)), 2),
            "checked": checked,
        }

    ok_ratio = ok_lines / valid_lines if valid_lines else 0.0
    if ok_lines >= min_ok_lines and ok_ratio >= min_ok_ratio:
        return {
            "pass": True,
            "reason": "AUTO_OK_LINELEVEL_PASS",
            "lines_total": len(norm_lines),
            "lines_valid": valid_lines,
            "lines_ok": ok_lines,
            "ok_ratio": round(ok_ratio, 2),
            "checked": checked,
        }

    return {
        "pass": False,
        "reason": "INSUFFICIENT_OK_LINES",
        "lines_total": len(norm_lines),
        "lines_valid": valid_lines,
        "lines_ok": ok_lines,
        "ok_ratio": round(ok_ratio, 2),
        "checked": checked,
    }

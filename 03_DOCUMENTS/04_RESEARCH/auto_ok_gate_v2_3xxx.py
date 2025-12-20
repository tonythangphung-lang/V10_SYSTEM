# auto_ok_gate_v2_3.py (Trí Tâm V15)
import re
from typing import Dict, Any, List, Tuple

def _safe_float(x, default=0.0) -> float:
    try:
        return float(x)
    except Exception:
        return default

def _extract_text(ocr_result: Dict[str, Any]) -> str:
    if not isinstance(ocr_result, dict):
        return ""
    t = ocr_result.get("text")
    if isinstance(t, str):
        return t
    t = ocr_result.get("raw_text")
    if isinstance(t, str):
        return t
    return ""

def _normalize(text: str) -> str:
    if not text:
        return ""
    s = text
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    s = s.replace("×", "x").replace("X", "x")
    s = re.sub(r"\s+", " ", s).strip()
    return s

# Trích xuất phương trình dạng: ( ... ) = -20  hoặc  10 + (-10) = 0
# Cố tình "rộng" để chịu được OCR bẩn.
EQ_RE = re.compile(
    r"(?P<lhs>[0-9\(\)\+\-\sx\.]{3,})\s*=\s*(?P<rhs>-?\s*[0-9]{1,4})"
)

def _extract_equations(text: str) -> List[str]:
    s = _normalize(text)

    # Nới rộng thêm: thay các ký tự lạ thành khoảng trắng (nhưng giữ toán tử chính)
    s = re.sub(r"[^0-9\(\)\+\-\sx\=\.\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()

    eqs = []
    for m in EQ_RE.finditer(s):
        lhs = (m.group("lhs") or "").strip()
        rhs = (m.group("rhs") or "").replace(" ", "").strip()
        eq = f"{lhs} = {rhs}"
        eq = re.sub(r"\s+", " ", eq).strip()
        # lọc tối thiểu: phải có số ở lhs
        if re.search(r"\d", lhs) and re.search(r"\d", rhs):
            eqs.append(eq)

    # loại trùng nếu OCR lặp
    uniq = []
    seen = set()
    for e in eqs:
        k = e.replace(" ", "")
        if k not in seen:
            seen.add(k)
            uniq.append(e)
    return uniq

def _is_equation_ok(eq: str) -> Tuple[bool, str]:
    # tiêu chuẩn cực nhẹ: có '=' + có toán tử + ký tự hợp lệ
    if "=" not in eq:
        return False, "NO_EQUAL"
    if not re.search(r"[0-9]", eq):
        return False, "NO_DIGIT"
    if not re.search(r"[\+\-x]", eq):
        return False, "NO_OPERATOR"
    if re.search(r"[^0-9\(\)\+\-\sx\=\.\s]", eq):
        return False, "ILLEGAL_CHARS"
    if len(eq) > 120:
        return False, "TOO_LONG"
    return True, "OK"

def auto_ok_gate_v2_3(
    ocr_result: Dict[str, Any],
    *,
    min_equations: int = 6,      # chỉnh: ảnh bài thường có >= 10 phép tính
    min_ok_ratio: float = 0.6,   # 60% phương trình trích xuất "trông hợp lệ"
) -> Dict[str, Any]:
    """
    AUTO_OK v2.3
    - Không cần OCR trả nhiều dòng
    - Trích xuất phương trình từ 1 khối text bằng dấu '='
    - PASS nếu đủ số phương trình + tỷ lệ hợp lệ đủ cao
    """
    text = _extract_text(ocr_result)
    norm = _normalize(text)
    eqs = _extract_equations(norm)

    checked = []
    ok = 0
    for e in eqs:
        is_ok, why = _is_equation_ok(e)
        checked.append({"eq": e, "ok": is_ok, "why": why})
        if is_ok:
            ok += 1

    total = len(eqs)
    ratio = (ok / total) if total else 0.0

    if total < min_equations:
        return {
            "pass": False,
            "reason": "INSUFFICIENT_EQUATIONS_EXTRACTED",
            "equations_total": total,
            "equations_ok": ok,
            "ok_ratio": round(ratio, 2),
            "checked": checked[:50],
        }

    if ratio >= min_ok_ratio:
        return {
            "pass": True,
            "reason": "AUTO_OK_EQUATIONLEVEL_PASS",
            "equations_total": total,
            "equations_ok": ok,
            "ok_ratio": round(ratio, 2),
            "checked": checked[:50],
        }

    return {
        "pass": False,
        "reason": "EQUATIONS_EXTRACTED_BUT_LOW_OK_RATIO",
        "equations_total": total,
        "equations_ok": ok,
        "ok_ratio": round(ratio, 2),
        "checked": checked[:50],
    }

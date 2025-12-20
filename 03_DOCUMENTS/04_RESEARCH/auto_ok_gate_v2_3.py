# auto_ok_gate_v2_3 do Minh Trí V3 code
from __future__ import annotations
import re
from typing import Dict, Any, List

# Một "equation" hợp lệ tối thiểu:
# - có dấu "=" đúng 1 lần
# - có ít nhất 2 chữ số
# - có ít nhất 1 toán tử + hoặc -
_EQ_RE = re.compile(r"^[0-9\(\)\s\+\-]+=[0-9\(\)\s\+\-]+$")

def _extract_equations(text: str) -> List[str]:
    # Chuẩn hóa: bỏ ký tự lạ, chỉ giữ tập ký tự math cơ bản
    cleaned = []
    for ch in text:
        if ch.isdigit() or ch in "+-=() \n\t\r":
            cleaned.append(ch)
        elif ch in "×xX":
            cleaned.append("*")  # nếu sau này cần
        else:
            cleaned.append(" ")
    s = "".join(cleaned)

    # Cắt dòng, gom candidate có "="
    eqs = []
    for ln in s.splitlines():
        ln = ln.strip()
        if not ln:
            continue
        # bỏ các chuỗi toàn '=' do lưới vở
        if set(ln) <= set("= "):
            continue
        if "=" not in ln:
            continue

        # Chỉ lấy đoạn quanh dấu '=' (tránh kéo cả lưới)
        # Loại bỏ nhiều '=' liên tiếp (grid)
        ln2 = re.sub(r"=+", "=", ln)

        # Bỏ số thứ tự "1)" "2)" ở đầu
        ln2 = re.sub(r"^\s*\d+\s*[\)\.]?\s*", "", ln2)

        # Loại các ký tự không hợp lệ
        ln2 = re.sub(r"[^0-9\(\)\s\+\-\=]", " ", ln2)
        ln2 = re.sub(r"\s+", " ", ln2).strip()

        eqs.append(ln2)
    return eqs


def auto_ok_gate(ocr: Dict[str, Any], min_equations_ok: int = 6) -> Dict[str, Any]:
    """
    min_equations_ok: bài dạng worksheet nhiều phép tính → đặt 6 hoặc 8.
    Nếu thầy test bài 1-2 phép tính, hạ xuống 1-2.
    """
    text = (ocr.get("text") or "")
    eqs = _extract_equations(text)

    ok = []
    for e in eqs:
        if e.count("=") != 1:
            continue
        # yêu cầu >=2 chữ số
        if sum(ch.isdigit() for ch in e) < 2:
            continue
        # yêu cầu có + hoặc -
        if ("+" not in e) and ("-" not in e):
            continue
        if _EQ_RE.match(e.replace(" ", "")) or _EQ_RE.match(e.replace(" ", "")):
            ok.append(e)

    equations_total = len(eqs)
    equations_ok = len(ok)

    if equations_ok < min_equations_ok:
        return {
            "pass": False,
            "reason": "INSUFFICIENT_EQUATIONS_EXTRACTED",
            "equations_total": equations_total,
            "equations_ok": equations_ok,
            "ok_ratio": (equations_ok / max(1, equations_total)),
            "sample_ok": ok[:5],
            "sample_all": eqs[:5],
        }

    return {
        "pass": True,
        "reason": "OK_SIMPLE_MATH_WORKSHEET",
        "equations_total": equations_total,
        "equations_ok": equations_ok,
        "ok_ratio": (equations_ok / max(1, equations_total)),
        "sample_ok": ok[:8],
    }

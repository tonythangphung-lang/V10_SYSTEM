import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


# -----------------------------
# Helpers: robust OCR parsing
# -----------------------------
def _get_lines_from_ocr(ocr_result: Any) -> List[Dict[str, Any]]:
    """
    Trả về list các line:
      [{"text": "...", "conf": 0.93}, ...]
    Hỗ trợ nhiều schema OCR khác nhau (dict/obj).
    """
    if ocr_result is None:
        return []

    # Case 1: dict with "lines"
    if isinstance(ocr_result, dict):
        if "lines" in ocr_result and isinstance(ocr_result["lines"], list):
            out = []
            for it in ocr_result["lines"]:
                if isinstance(it, dict):
                    out.append({"text": str(it.get("text", "")).strip(),
                                "conf": float(it.get("conf", it.get("confidence", 0.0)) or 0.0)})
                else:
                    out.append({"text": str(it).strip(), "conf": 0.0})
            return [x for x in out if x["text"]]
        # Case 2: dict with "text" (single block)
        if "text" in ocr_result:
            txt = str(ocr_result.get("text", "")).strip()
            if not txt:
                return []
            # split by newline
            lines = [t.strip() for t in txt.splitlines() if t.strip()]
            conf = float(ocr_result.get("conf", ocr_result.get("confidence", 0.0)) or 0.0)
            return [{"text": t, "conf": conf} for t in lines]

    # Case 3: object with attribute "lines" / "text"
    lines_attr = getattr(ocr_result, "lines", None)
    if isinstance(lines_attr, list):
        out = []
        for it in lines_attr:
            if isinstance(it, dict):
                out.append({"text": str(it.get("text", "")).strip(),
                            "conf": float(it.get("conf", it.get("confidence", 0.0)) or 0.0)})
            else:
                out.append({"text": str(getattr(it, "text", it)).strip(),
                            "conf": float(getattr(it, "conf", getattr(it, "confidence", 0.0)) or 0.0)})
        return [x for x in out if x["text"]]

    text_attr = getattr(ocr_result, "text", None)
    if isinstance(text_attr, str):
        txt = text_attr.strip()
        if not txt:
            return []
        lines = [t.strip() for t in txt.splitlines() if t.strip()]
        conf = float(getattr(ocr_result, "conf", getattr(ocr_result, "confidence", 0.0)) or 0.0)
        return [{"text": t, "conf": conf} for t in lines]

    # fallback
    return []


def _norm_line(s: str) -> str:
    s = s.strip()

    # Normalize minus variants (−, –) -> "-"
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")

    # Common OCR confusions: "O"->"0" only when surrounded by digits? keep conservative
    # Here we avoid aggressive replacements.

    # remove duplicate spaces
    s = re.sub(r"\s+", " ", s)

    return s


def _has_too_much_text(line: str) -> bool:
    # nếu chữ cái nhiều => thường là lời văn / giải thích dài
    letters = re.findall(r"[A-Za-zÀ-ỹ]", line)
    return len(letters) >= 8  # ngưỡng nhỏ để đẩy lời văn sang 4V10


def _looks_like_math(line: str) -> bool:
    # Có ít nhất 1 số và 1 toán tử/cấu trúc
    has_digit = re.search(r"\d", line) is not None
    has_op = re.search(r"[=\+\-\*/\(\)\^]", line) is not None
    return has_digit and has_op


@dataclass
class GateResult:
    pass_: bool
    reason: str
    lines_total: int
    lines_ok: int
    ok_ratio: float
    conf_min: float
    conf_avg: float
    matched: List[Dict[str, Any]]


def _load_library(path: str) -> Dict[str, Any]:
    p = Path(path)
    if not p.exists():
        # auto create minimal library
        base = {
            "version": 1,
            "min_conf_line": 0.55,
            "min_ok_ratio": 0.70,
            "patterns": [
                # Arithmetic/simple equality
                {"id": "arith_eq", "regex": r"^\s*[-+]?\d+(\s*[-+*/]\s*[-+]?\d+)+\s*=\s*[-+]?\d+\s*$"},
                # Expression without '=' (list drills)
                {"id": "arith_expr", "regex": r"^\s*[-+]?\d+(\s*[-+*/]\s*[-+]?\d+)+\s*$"},
                # "x = ..." basic
                {"id": "x_eq", "regex": r"^\s*[xX]\s*=\s*[-+]?\d+(\s*[-+*/]\s*[-+]?\d+)*\s*$"},
                # linear form: ax + b = c (very basic)
                {"id": "lin_eq", "regex": r"^\s*[-+]?\d*\s*[xX]\s*([-+]\s*\d+)?\s*=\s*[-+]?\d+(\s*[-+]\s*\d+)?\s*$"},
            ],
        }
        p.write_text(json.dumps(base, indent=2, ensure_ascii=False), encoding="utf-8")
        return base

    return json.loads(p.read_text(encoding="utf-8"))


def auto_ok_gate_v2(
    ocr_result: Any,
    radar: Optional[Dict[str, Any]] = None,
    invariants: Optional[Dict[str, Any]] = None,
    pattern_library_path: str = "pattern_library.json",
) -> Dict[str, Any]:
    """
    Gate V2:
    - Không cấm 'biến/căn' theo kiểu V1 nữa.
    - Đi theo line-level: mỗi dòng nếu match pattern an toàn => OK.
    - Nếu >= min_ok_ratio dòng OK và conf đủ => PASS.
    - Nếu fail -> trả fail_reason rõ ràng để debug.
    """
    lib = _load_library(pattern_library_path)
    min_conf = float(lib.get("min_conf_line", 0.55))
    min_ok_ratio = float(lib.get("min_ok_ratio", 0.70))

    # Radar / invariants: nếu thầy muốn giữ "safe" thì vẫn chặn khi risk_score cao
    risk_score = 0
    if isinstance(radar, dict):
        risk_score = int(radar.get("risk_score", 0) or 0)
    if risk_score >= 3:
        return asdict(GateResult(False, "RISK_REJECT", 0, 0, 0.0, 0.0, 0.0, []))

    lines = _get_lines_from_ocr(ocr_result)
    if not lines:
        return asdict(GateResult(False, "NO_OCR_LINES", 0, 0, 0.0, 0.0, 0.0, []))

    # compile regex
    compiled: List[Tuple[str, re.Pattern]] = []
    for p in lib.get("patterns", []):
        try:
            compiled.append((p.get("id", "unknown"), re.compile(p["regex"])))
        except Exception:
            continue

    matched: List[Dict[str, Any]] = []
    confs = []
    ok_count = 0

    for idx, it in enumerate(lines, start=1):
        raw = str(it.get("text", "")).strip()
        conf = float(it.get("conf", 0.0) or 0.0)
        confs.append(conf)

        line = _norm_line(raw)

        # bỏ các dòng kiểu số thứ tự "1." "2)"... vẫn cho pass nếu phần còn lại match
        line2 = re.sub(r"^\s*\d+\s*[\)\.\:]\s*", "", line).strip()

        # Heuristic: nếu quá nhiều chữ (lời giải văn bản) => không auto-ok
        if _has_too_much_text(line2):
            matched.append({"line": idx, "text": raw, "conf": conf, "ok": False, "why": "TOO_MUCH_TEXT"})
            continue

        if not _looks_like_math(line2):
            matched.append({"line": idx, "text": raw, "conf": conf, "ok": False, "why": "NOT_MATHY"})
            continue

        if conf < min_conf:
            matched.append({"line": idx, "text": raw, "conf": conf, "ok": False, "why": "LOW_CONF"})
            continue

        hit = None
        for pid, rgx in compiled:
            if rgx.match(line2):
                hit = pid
                break

        if hit:
            ok_count += 1
            matched.append({"line": idx, "text": raw, "norm": line2, "conf": conf, "ok": True, "pattern_id": hit})
        else:
            matched.append({"line": idx, "text": raw, "norm": line2, "conf": conf, "ok": False, "why": "NO_PATTERN_MATCH"})

    total = len(lines)
    ok_ratio = ok_count / total if total else 0.0
    conf_min = min(confs) if confs else 0.0
    conf_avg = sum(confs) / len(confs) if confs else 0.0

    # PASS logic: đa số dòng là pattern an toàn
    if ok_ratio >= min_ok_ratio and ok_count >= 2:
        return asdict(GateResult(True, "PASS", total, ok_count, ok_ratio, conf_min, conf_avg, matched))

    # FAIL with best reason
    reason = "LOW_OK_RATIO"
    if ok_count == 0:
        reason = "ZERO_OK_LINES"
    return asdict(GateResult(False, reason, total, ok_count, ok_ratio, conf_min, conf_avg, matched))

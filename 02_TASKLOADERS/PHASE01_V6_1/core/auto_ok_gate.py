# auto_ok_gate.py
# Phase01.5 - AUTO_OK_GATE
# Purpose:
#   Decide whether an image can be safely "AUTO_OK" (handled by Phase01) without routing to 4V10.
#   This gate is STRICT by default: FAIL-safe is always preferred.
#
# Dependencies: Python standard library only (Zero-Cost, no external packages).
#
# Integration contract (minimal):
#   Input:
#     - ocr_text: str              (text extracted from OCR; may be multi-line)
#     - ocr_confidence: float      (0.0..1.0) aggregated confidence score from OCR (caller provides)
#     - invariants: dict           (Phase01 invariants output; caller provides)
#     - config: dict (optional)    (override thresholds)
#   Output:
#     - dict with fields:
#         auto_ok: bool
#         fail_reason_code: str
#         fail_reason: str
#         features: dict (debuggable features used for decision)
#
# Notes:
#   - This gate does NOT "grade" correctness. It only decides whether the case is safe to be
#     processed without expert reasoning (4V10).
#   - When unsure => auto_ok = False.

from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import Dict, Any, List, Tuple, Optional


# -----------------------------
# Configuration (strict defaults)
# -----------------------------

DEFAULT_CONFIG: Dict[str, Any] = {
    # (A) OCR confidence threshold: strict by default
    "min_ocr_confidence": 0.95,

    # (B) Structure constraints
    "max_lines": 1,                 # AUTO_OK v1: exactly 1 line
    "max_ops_per_line": 1,          # only 1 operation (+ or -)
    "allow_equals": True,           # allow optional '=' sign
    "require_question_mark": False, # set True if you want '?' as a must (often unnecessary)

    # (C) Invariants requirements (keys expected in invariants dict)
    "required_invariants_true": [
        "content_preserved",
        "step_consistency",
        "pedagogy_minimum",
    ],

    # (D) Ambiguity / mess detection (very conservative)
    "reject_if_contains": [
        # letters / variables
        r"[A-Za-z]",

        # common advanced math markers
        r"[√∛∜]",           # roots
        r"[Δ∈∀∃]",          # symbols
        r"[≥≤≠≈]",          # relations
        r"\b(sin|cos|tan|log|ln)\b",

        # multiple equals (often multi-step derivation)
        r"=.*=",

        # fraction-like risk: handwritten fractions are hard (tune later)
        r"[/\\]",

        # long explanatory words (Vietnamese + English minimal list)
        r"\b(vậy|suy ra|do đó|kết luận|chứng minh|giải|ta có)\b",
        r"\b(therefore|prove|solution|we have)\b",
    ],

    # Allowed characters for AUTO_OK (whitelist-ish). We still allow spaces.
    "allowed_charset_pattern": r"^[0-9\-\+\(\)\=\?\s]+$",

    # (E) Pedagogy safe: only allow integer arithmetic (no decimals)
    "reject_decimals": True,
}


# -----------------------------
# Data model
# -----------------------------

@dataclass
class AutoOkDecision:
    auto_ok: bool
    fail_reason_code: str
    fail_reason: str
    features: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# -----------------------------
# Helpers: feature extraction
# -----------------------------

_OP_PATTERN = re.compile(r"(?P<op>[\+\-])")
_MULTIPLE_SPACES = re.compile(r"\s+")


def _normalize_text(s: str) -> str:
    # Normalize minus: replace unicode minus with ASCII hyphen
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    # Normalize parentheses
    s = s.replace("[", "(").replace("]", ")")
    # Collapse whitespace
    s = _MULTIPLE_SPACES.sub(" ", s).strip()
    return s


def _split_lines(s: str) -> List[str]:
    # Keep only non-empty lines after normalization
    lines = [ln.strip() for ln in s.splitlines()]
    return [ln for ln in lines if ln]


def _count_ops(line: str) -> int:
    # Count + or - operators, but avoid counting unary sign inside numbers like "-5"
    # Strategy:
    #   - Remove leading sign
    #   - Remove signs immediately after '(' or '=' or start of line (unary)
    #   - Then count remaining +/-
    t = line

    # remove leading unary sign
    t = re.sub(r"^\s*[\+\-]\s*", "", t)

    # remove unary signs after '(' or '='
    t = re.sub(r"(\(|=)\s*[\+\-]\s*(?=\d)", r"\1", t)

    # now count remaining operators
    return len(_OP_PATTERN.findall(t))


def _contains_any_regex(s: str, patterns: List[str]) -> Tuple[bool, Optional[str]]:
    for p in patterns:
        if re.search(p, s, flags=re.IGNORECASE):
            return True, p
    return False, None


def _allowed_charset_ok(s: str, allowed_pattern: str) -> bool:
    return re.match(allowed_pattern, s) is not None


def _has_decimal(s: str) -> bool:
    # decimal point or comma decimals
    return bool(re.search(r"\d[\.,]\d", s))


# -----------------------------
# Core decision logic
# -----------------------------

def auto_ok_gate(
    ocr_text: str,
    ocr_confidence: float,
    invariants: Dict[str, Any],
    config: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Decide AUTO_OK (Phase01 handles) vs FAIL (fallback to Phase01 judgement/routing -> likely 4V10).

    Returns dict:
      {
        "auto_ok": bool,
        "fail_reason_code": "A|B|C|D|E|OK",
        "fail_reason": str,
        "features": {...}
      }
    """
    cfg = dict(DEFAULT_CONFIG)
    if config:
        cfg.update(config)

    norm = _normalize_text(ocr_text or "")
    lines = _split_lines(norm)

    features: Dict[str, Any] = {
        "ocr_confidence": ocr_confidence,
        "normalized_text": norm,
        "line_count": len(lines),
        "lines": lines,
        "invariants": invariants,
    }

    # (A) OCR confidence
    if ocr_confidence is None or ocr_confidence < float(cfg["min_ocr_confidence"]):
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="A",
            fail_reason=f"OCR confidence below threshold ({ocr_confidence} < {cfg['min_ocr_confidence']})",
            features=features,
        ).to_dict()

    # (B) Structure constraints
    if len(lines) == 0:
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="B",
            fail_reason="Empty OCR text after normalization",
            features=features,
        ).to_dict()

    if len(lines) > int(cfg["max_lines"]):
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="B",
            fail_reason=f"Too many lines for AUTO_OK (lines={len(lines)} > {cfg['max_lines']})",
            features=features,
        ).to_dict()

    line = lines[0]
    ops = _count_ops(line)
    features["ops_in_line"] = ops

    if ops > int(cfg["max_ops_per_line"]):
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="B",
            fail_reason=f"Too many operations in line (ops={ops} > {cfg['max_ops_per_line']})",
            features=features,
        ).to_dict()

    if not cfg["allow_equals"] and "=" in line:
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="B",
            fail_reason="Equals sign not allowed in AUTO_OK config",
            features=features,
        ).to_dict()

    if cfg["require_question_mark"] and "?" not in line:
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="B",
            fail_reason="Question mark required but not found",
            features=features,
        ).to_dict()

    # (C) Invariants requirements
    required = list(cfg.get("required_invariants_true", []))
    missing_or_false = []
    for k in required:
        if invariants.get(k) is not True:
            missing_or_false.append(k)
    features["invariants_missing_or_false"] = missing_or_false

    if missing_or_false:
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="C",
            fail_reason=f"Invariants not satisfied: {missing_or_false}",
            features=features,
        ).to_dict()

    # (D) Ambiguity / forbidden markers
    # 1) charset whitelist-like check
    if not _allowed_charset_ok(line, cfg["allowed_charset_pattern"]):
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="D",
            fail_reason="Contains characters outside allowed charset for AUTO_OK",
            features=features,
        ).to_dict()

    # 2) forbidden patterns
    hit, pattern = _contains_any_regex(line, cfg["reject_if_contains"])
    features["reject_pattern_hit"] = pattern
    if hit:
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="D",
            fail_reason=f"Rejected due to forbidden pattern: {pattern}",
            features=features,
        ).to_dict()

    # (E) Pedagogy safe constraints (no decimals, etc.)
    if cfg.get("reject_decimals", True) and _has_decimal(line):
        return AutoOkDecision(
            auto_ok=False,
            fail_reason_code="E",
            fail_reason="Decimals detected; not safe for AUTO_OK v1",
            features=features,
        ).to_dict()

    # If all checks pass -> AUTO_OK
    return AutoOkDecision(
        auto_ok=True,
        fail_reason_code="OK",
        fail_reason="AUTO_OK_GATE passed (simple integer arithmetic, safe)",
        features=features,
    ).to_dict()


# -----------------------------
# Minimal CLI self-test (optional)
# -----------------------------
if __name__ == "__main__":
    # Quick sanity checks (does not require OCR engine).
    demo_invariants = {
        "content_preserved": True,
        "step_consistency": True,
        "pedagogy_minimum": True,
    }

    samples = [
        ("7 - 12 = ?", 0.98),
        ("-5 + 9 = ?", 0.99),
        ("6 × (-3) = ?", 0.99),     # should FAIL because '×' not in allowed charset
        ("(-10) - (-2)", 0.97),
        ("Giải: 7 - 12", 0.99),     # should FAIL because Vietnamese word
        ("7 - 12 = -5 = ok", 0.99), # should FAIL because letters and multiple equals
    ]

    for txt, conf in samples:
        decision = auto_ok_gate(txt, conf, demo_invariants)
        print(f"\nINPUT: {txt!r} | conf={conf}")
        print(decision)

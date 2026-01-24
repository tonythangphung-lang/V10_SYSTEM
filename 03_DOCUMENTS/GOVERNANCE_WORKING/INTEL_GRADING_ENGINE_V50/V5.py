#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V5.py - IntelGradingMaster V5 (Prototype)
Tổng hợp các cải tiến: modular pipeline, safe_sympify, canonicalizer,
number/unit extractor, graph reasoning (mind-map), fuzzy matching,
dynamic rubric (JSON), feedback loop (SQLite), redteam/protector/arbitrer.

Mục tiêu: nền tảng để phát triển hệ chấm tự động, nhạy bén phát hiện lỗi tư duy,
có explainability (chain of evidence) và chế độ human-in-loop cho edge cases.
"""

from __future__ import annotations
import re
import json
import time
import sqlite3
import uuid
import math
import multiprocessing as mp
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional, Tuple
from functools import lru_cache
from rapidfuzz import fuzz
import networkx as nx
import sympy as sp

# Optional: pint for unit-awareness (install if needed)
try:
    from pint import UnitRegistry
    UREG = UnitRegistry()
except Exception:
    UREG = None

# ---------------------------
# Config / Defaults
# ---------------------------
DEFAULT_RULES = {
    "MISSING_UNIT": {
        "id": "MISSING_UNIT", "desc": "Thiếu đơn vị ở kết quả số", "deduct": 0.5
    },
    "WRONG_OPERATION": {
        "id": "WRONG_OPERATION", "desc": "Phép toán sai so với bước trước", "deduct": 1.0
    },
    "SYNTAX_ERROR": {
        "id": "SYNTAX_ERROR", "desc": "Lỗi cú pháp/biểu thức", "deduct": 1.0
    },
    "CONCEPTUAL_ERROR": {
        "id": "CONCEPTUAL_ERROR", "desc": "Lỗi tư duy/giả thiết sai", "deduct": 2.0
    }
}

SAFE_SYMPY_TIMEOUT = 2.0  # seconds for sympy parse/eval

FEEDBACK_DB = "grading_feedback.db"
RULES_FILE = "rules.json"  # externalizable rubric


# ---------------------------
# Utilities
# ---------------------------
def load_rules(path: str = RULES_FILE) -> Dict[str, Any]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return DEFAULT_RULES.copy()


def init_feedback_db(path: str = FEEDBACK_DB):
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id TEXT PRIMARY KEY,
            timestamp REAL,
            problem TEXT,
            student_work TEXT,
            grader_output TEXT,
            teacher_adjustment TEXT
        )
    """)
    conn.commit()
    return conn


def save_feedback(conn: sqlite3.Connection, problem: str, student_work: str, grader_output: Dict, teacher_adjustment: Optional[str] = None):
    c = conn.cursor()
    rec_id = str(uuid.uuid4())
    c.execute("INSERT INTO feedback (id, timestamp, problem, student_work, grader_output, teacher_adjustment) VALUES (?, ?, ?, ?, ?, ?)",
              (rec_id, time.time(), problem, student_work, json.dumps(grader_output, ensure_ascii=False), teacher_adjustment))
    conn.commit()
    return rec_id


# ---------------------------
# Safe Sympy wrapper (with timeout)
# ---------------------------
def _sympify_worker(expr: str, queue: mp.Queue):
    try:
        # very basic cleanup common tokens
        cleaned = expr.replace("√", "sqrt").replace("^", "**").replace("÷", "/").replace("×", "*")
        # Remove non-ascii except math symbols
        # Note: further normalization may be needed for VN specific tokens
        res = sp.sympify(cleaned, evaluate=True)
        queue.put(("ok", res))
    except Exception as e:
        queue.put(("err", str(e)))


def safe_sympify(expr: str, timeout: float = SAFE_SYMPY_TIMEOUT):
    """Try to sympify expression safely with timeout via multiprocessing."""
    q = mp.Queue()
    p = mp.Process(target=_sympify_worker, args=(expr, q))
    p.start()
    p.join(timeout)
    if p.is_alive():
        p.terminate()
        return None, "timeout"
    if not q.empty():
        status, payload = q.get()
        if status == "ok":
            return payload, None
        else:
            return None, payload
    return None, "unknown_error"


# ---------------------------
# Canonicalization & Number/Unit Extraction
# ---------------------------
NUM_RE = re.compile(r"(?P<num>-?\d+(?:[.,]\d+)?(?:/\d+)?(?:e[+-]?\d+)?)", re.IGNORECASE)
FRACTION_RE = re.compile(r"(\d+)\s*/\s*(\d+)")


def parse_fraction_like(s: str):
    # support "a/b" to Rational
    m = FRACTION_RE.search(s)
    if m:
        try:
            a = int(m.group(1)); b = int(m.group(2))
            return sp.Rational(a, b)
        except Exception:
            return None
    return None


def canonical_number(text: str):
    # find first numeric token, return sympy Rational or float
    m = NUM_RE.search(text)
    if not m:
        # try written numbers? (expand later)
        return None
    raw = m.group("num")
    raw_clean = raw.replace(",", ".")
    # fraction detection
    frac = parse_fraction_like(raw_clean)
    if frac is not None:
        return frac
    try:
        if "/" in raw_clean:
            a, b = raw_clean.split("/")
            return sp.Rational(int(a), int(b))
        if "e" in raw_clean.lower():
            return float(raw_clean)
        if "." in raw_clean:
            return float(raw_clean)
        return int(raw_clean)
    except Exception:
        try:
            return float(raw_clean)
        except Exception:
            return None


UNIT_RE = re.compile(r"\b(km|m|cm|mm|kg|g|s|ms|°|deg|rad)\b", re.IGNORECASE)


def extract_numbers_and_units(text: str) -> List[Dict[str, Any]]:
    """Extract numeric tokens and nearby units, with position info."""
    results = []
    for m in NUM_RE.finditer(text):
        token = m.group()
        start, end = m.span()
        context = text[max(0, start-20):min(len(text), end+20)]
        num = canonical_number(token)
        unit_search = UNIT_RE.search(context)
        unit = unit_search.group(0) if unit_search else None
        results.append({"raw": token, "num": num, "unit": unit, "pos": (start, end), "context": context})
    return results


# ---------------------------
# Ingestion & OCR placeholder
# ---------------------------
def ingest_input(input_data: str, is_image: bool = False) -> str:
    """
    Ingest raw input. If is_image True, call OCR (placeholder).
    Return plain text of problem or student work.
    """
    if is_image:
        # Placeholder: Integrate MathPix / Tesseract / custom Math OCR here
        # Example: return call_mathpix_api(image_path)
        raise NotImplementedError("OCR integration required for image input.")
    else:
        return input_data


# ---------------------------
# Simple NLP split to steps (heuristics)
# ---------------------------
SPLIT_CUES = ["\n", ";", ".", "=>", "→", "→", "\t"]


def split_to_steps(text: str) -> List[str]:
    # split by line and punctuation while keeping math expressions
    lines = [l.strip() for l in re.split(r"\n+", text) if l.strip()]
    steps = []
    for line in lines:
        # keep decimals and fractions intact; split long lines by semicolon or '->'
        parts = re.split(r";|->|=>|→", line)
        for p in parts:
            p = p.strip()
            if p:
                steps.append(p)
    # if still too coarse, split further by ". " but preserve decimal points
    refined = []
    for s in steps:
        # naive split by ". " if sentence length long
        if len(s) > 200:
            sub = re.split(r"(?<=[^\d]\.)\s+", s)
            refined.extend([x.strip() for x in sub if x.strip()])
        else:
            refined.append(s)
    return refined


# ---------------------------
# Mind-map / Graph Reasoning
# ---------------------------
@dataclass
class ReasonNode:
    id: str
    text: str
    num_extracted: List[Dict[str, Any]] = field(default_factory=list)
    sympy_expr: Optional[Any] = None
    confidence: float = 1.0
    error_flag: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


class MindMap:
    def __init__(self):
        self.G = nx.DiGraph()

    def add_node(self, node: ReasonNode):
        self.G.add_node(node.id, data=node)

    def add_edge(self, src_id: str, tgt_id: str, reason: str = ""):
        self.G.add_edge(src_id, tgt_id, reason=reason)

    def build_from_steps(self, steps: List[str]):
        # Heuristic: sequential dependency + keyword cues
        prev_id = None
        for i, s in enumerate(steps):
            nid = f"n{i+1}"
            node = ReasonNode(id=nid, text=s, num_extracted=extract_numbers_and_units(s))
            # attempt sympify small expressions (best-effort)
            expr, err = safe_sympify(s)
            if expr is not None:
                node.sympy_expr = expr
            self.add_node(node)
            if prev_id:
                # default sequential dependency
                self.add_edge(prev_id, nid, reason="sequential")
            # attempt find deliberate dependency cues: "do đó", "vì", "suy ra", "=>"
            prev_id = nid

    def detect_root_errors(self, rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Simple heuristic detection:
         - Syntax errors: sympy parsing errors
         - Missing unit if numeric result and no unit in node
         - Conceptual errors: contradictory numeric relation between related nodes
        Returns list of error dicts.
        """
        errors = []
        for nid, data in self.G.nodes(data=True):
            node: ReasonNode = data["data"]
            # Syntax / sympy parse check
            if node.sympy_expr is None:
                # not necessarily an error; flag low-confidence
                # if contains math tokens but failed to parse -> syntax error
                if re.search(r"[0-9=+\-*/^√÷×∫∑πθ]", node.text):
                    node.error_flag = "SYNTAX_ERROR"
                    errors.append({"node": nid, "type": "SYNTAX_ERROR", "text": node.text, "score": 0.5})
            # Missing unit: if numeric result present and no unit found nearby
            nums = node.num_extracted
            if nums:
                for num in nums:
                    if num["unit"] is None:
                        # if context suggests this is a final answer (keyword: "đáp án", "vậy", "nên", "=" followed by number)
                        if re.search(r"(Đáp án|đáp án|vậy|nên|=)\s*$|= *" + re.escape(num["raw"]), node.text, re.IGNORECASE):
                            node.error_flag = "MISSING_UNIT"
                            errors.append({"node": nid, "type": "MISSING_UNIT", "text": node.text, "score": 0.6})
            # Contradiction detection: check if a node states A=B and later node states A!=B (simple heuristic)
            # iterate descendants to find contradictions (expensive if graph large)
        # Contradiction pass
        for src, tgt, data in self.G.edges(data=True):
            src_node: ReasonNode = self.G.nodes[src]["data"]
            tgt_node: ReasonNode = self.G.nodes[tgt]["data"]
            if src_node.sympy_expr is not None and tgt_node.sympy_expr is not None:
                try:
                    eq = sp.simplify(sp.Eq(src_node.sympy_expr, tgt_node.sympy_expr))
                    # if simplified eq is False -> potential conceptual mismatch
                    if eq == False:
                        tgt_node.error_flag = "CONCEPTUAL_ERROR"
                        errors.append({"node": tgt, "type": "CONCEPTUAL_ERROR", "text": tgt_node.text, "score": 0.9, "reason": f"Contradicts {src}"})
                except Exception:
                    pass
        # dedupe errors by node
        unique = {}
        for e in errors:
            key = e["node"]
            if key not in unique or e.get("score", 0) > unique[key].get("score", 0):
                unique[key] = e
        return list(unique.values())


# ---------------------------
# Redteam / Protector / Arbiter (simple)
# ---------------------------
def redteam_attacker(mindmap: MindMap) -> Dict[str, Any]:
    # Aggressively find errors (low threshold)
    errs = mindmap.detect_root_errors(load_rules())
    return {"role": "attacker", "errors": errs, "confidence": 0.7}


def redteam_protector(mindmap: MindMap) -> Dict[str, Any]:
    # Conservative: only report high confidence errors
    errs = mindmap.detect_root_errors(load_rules())
    filtered = [e for e in errs if e.get("score", 0) >= 0.8]
    return {"role": "protector", "errors": filtered, "confidence": 0.9}


def arbiter_decide(attacker: Dict[str, Any], protector: Dict[str, Any], mindmap: MindMap) -> Dict[str, Any]:
    """
    Simple arbiter logic: if disagreement, call external LLM or use heuristics.
    Here we implement a heuristic: union of errors, annotate source votes.
    """
    errs = {}
    for e in attacker.get("errors", []):
        k = e["node"]
        errs.setdefault(k, {"votes": 0, "types": set(), "details": []})
        errs[k]["votes"] += 1
        errs[k]["types"].add(e["type"])
        errs[k]["details"].append(("attacker", e))
    for e in protector.get("errors", []):
        k = e["node"]
        errs.setdefault(k, {"votes": 0, "types": set(), "details": []})
        errs[k]["votes"] += 1
        errs[k]["types"].add(e["type"])
        errs[k]["details"].append(("protector", e))
    # For nodes with ties or low confidence, mark for human review (or LLM)
    decisions = []
    for k, v in errs.items():
        decision = {"node": k, "types": list(v["types"]), "votes": v["votes"], "details": v["details"]}
        if v["votes"] == 1:
            decision["action"] = "flag_for_review"
        else:
            decision["action"] = "auto_penalize"
        decisions.append(decision)
    return {"decisions": decisions, "summary": {"n_errors": len(decisions)}}


# ---------------------------
# Grader Engine
# ---------------------------
@dataclass
class GradeReport:
    student_name: str
    final_score: float
    max_score: float
    deductions: List[Dict[str, Any]] = field(default_factory=list)
    evidence: List[Dict[str, Any]] = field(default_factory=list)
    mindmap: Dict[str, Any] = field(default_factory=dict)


class IntelGraderV5:
    def __init__(self, rules_path: str = RULES_FILE, feedback_db_path: str = FEEDBACK_DB):
        self.rules = load_rules(rules_path)
        self.feedback_conn = init_feedback_db(feedback_db_path)

    def grade(self, problem: str, student_work: str, student_name: str = "Unknown", is_image: bool = False) -> GradeReport:
        # Ingest
        ptxt = ingest_input(problem, is_image=False)
        stxt = ingest_input(student_work, is_image=is_image)  # note: student_work might be image
        # Steps
        steps = split_to_steps(stxt)
        mind = MindMap()
        mind.build_from_steps(steps)

        # Redteam
        attacker = redteam_attacker(mind)
        protector = redteam_protector(mind)
        arbiter = arbiter_decide(attacker, protector, mind)

        # compute score: start from max (10 default)
        max_score = 10.0
        deductions = []
        for d in arbiter["decisions"]:
            node_id = d["node"]
            node = mind.G.nodes[node_id]["data"]
            # choose top type
            types = d["types"]
            # pick highest deduct from rules
            deduct = 0.0
            deduct_reasons = []
            for t in types:
                rule = self.rules.get(t) or DEFAULT_RULES.get(t)
                if rule:
                    deduct += rule.get("deduct", 0.0)
                    deduct_reasons.append(rule.get("desc"))
            # cap deduction to max_score
            if deduct > max_score:
                deduct = max_score
            deductions.append({"node": node_id, "text": node.text, "deduct": deduct, "types": list(types), "reason": deduct_reasons})
        total_deduct = sum(d["deduct"] for d in deductions)
        final_score = max(max_score - total_deduct, 0.0)

        # prepare evidence
        evidence = []
        for nid, data in mind.G.nodes(data=True):
            node: ReasonNode = data["data"]
            evidence.append({
                "id": nid,
                "text": node.text,
                "num_extracted": node.num_extracted,
                "sympy_expr": str(node.sympy_expr) if node.sympy_expr is not None else None,
                "error_flag": node.error_flag
            })

        # package mindmap serializable
        mm = {"nodes": [{ "id": n, "text": mind.G.nodes[n]["data"].text } for n in mind.G.nodes()],
              "edges": [{"src": s, "tgt": t, "reason": mind.G.edges[s,t].get("reason","")} for s,t in mind.G.edges()]}

        report = GradeReport(student_name=student_name, final_score=final_score, max_score=max_score, deductions=deductions, evidence=evidence, mindmap=mm)

        # Save feedback entry (auto) for audit; teacher can adjust later
        save_feedback(self.feedback_conn, ptxt, stxt, asdict(report), teacher_adjustment=None)

        return report


# ---------------------------
# Reporting (console / simple JSON)
# ---------------------------
def pretty_report(report: GradeReport) -> str:
    s = []
    s.append(f"Student: {report.student_name}")
    s.append(f"Score: {report.final_score:.2f}/{report.max_score}")
    s.append("Deductions:")
    if report.deductions:
        for d in report.deductions:
            s.append(f" - Node {d['node']}: -{d['deduct']} ({', '.join(d['types'])}) -> {d['reason']}")
    else:
        s.append(" - None")
    s.append("Evidence (per node):")
    for e in report.evidence:
        s.append(f" - {e['id']}: {e['text']} | nums: {e['num_extracted']} | sympy: {e['sympy_expr']} | flag: {e['error_flag']}")
    return "\n".join(s)


# ---------------------------
# CLI Example (for quick test)
# ---------------------------
if __name__ == "__main__":
    # quick interactive demo
    # Example problem and student_work - you can change to test many cases
    problem = "Cho tam giác ABC vuông tại A, AB = 3 cm, AC = 4 cm. Tính BC."
    student_work = """
    Vì tam giác ABC vuông tại B nên AC = sqrt(AB**2 + BC**2).
    Thay số: AC = sqrt(3**2 + BC**2) => 4 = sqrt(9 + BC**2) => 16 = 9 + BC**2 => BC**2 = 7 => BC = sqrt(7) cm.
    Đáp án: BC = 5
    """
    grader = IntelGraderV5()
    rep = grader.grade(problem, student_work, student_name="HS001", is_image=False)
    print(pretty_report(rep))
    # The demo above intentionally contains conceptual contradictions to show detection.

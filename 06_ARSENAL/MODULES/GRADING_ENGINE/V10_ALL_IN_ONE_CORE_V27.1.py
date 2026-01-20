# V27_TEACHER_ENGINE (skeleton) — 4V10 multi-layer, CORE-first, Evidence-gated, Template-lock
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any, Tuple
import re

# -----------------------------
# Data models
# -----------------------------
@dataclass
class Evidence:
    snippet: str
    location_hint: str  # e.g., "line 7", "step 3", "near equation (2)"
    confidence: float   # 0..1

@dataclass
class ErrorItem:
    code: str
    message: str
    severity: str       # "CORE" | "FORM"
    evidence: Evidence
    impact: str         # "fatal" | "major" | "minor"
    deduct: float       # points

@dataclass
class Reconstruction:
    lines: List[str]
    anchors: List[str] = field(default_factory=list)
    unknowns: List[str] = field(default_factory=list)

@dataclass
class GradeResult:
    verified_errors: List[ErrorItem]
    human_flags: List[str]
    score: float
    filled_tex: str

# -----------------------------
# Libraries
# -----------------------------
class ErrorCatalog:
    """Load DANH_MUC_LOI_V2.8.1.txt then map to internal severity/impact defaults."""
    def __init__(self, raw_text: str):
        self.raw = raw_text
        # Minimal parser: expects lines like "L01: ...", "P03: ..."
        self.map: Dict[str, str] = {}
        for line in raw_text.splitlines():
            m = re.match(r"^\s*([A-Z]\d{2})\s*[:\-]\s*(.+)$", line.strip())
            if m:
                self.map[m.group(1)] = m.group(2).strip()

    def label(self, code: str) -> str:
        return self.map.get(code, "Mã lỗi chưa định nghĩa")

class TemplateLock:
    """main.tex is immutable. Only replace placeholders that already exist."""
    def __init__(self, main_tex: str, allowed_placeholders: List[str]):
        self.main_tex = main_tex
        self.allowed = allowed_placeholders

    def fill(self, kv: Dict[str, str]) -> str:
        tex = self.main_tex
        for k, v in kv.items():
            if k not in self.allowed:
                # hard fail: trying to inject new structure
                raise ValueError(f"TemplateLock violation: placeholder {k} not allowed")
            tex = tex.replace(f"<<{k}>>", v)
        return tex

# -----------------------------
# Agents (4V10)
# -----------------------------
class AgentChinh:
    """Reconstruct student solution. No guessing. Mark unknowns as HumanFlag."""
    def reconstruct(self, extracted_text: str) -> Reconstruction:
        if not extracted_text or not extracted_text.strip():
            return Reconstruction(lines=[], unknowns=["HumanFlag: no text extracted"])

        # Normalize + split lines (simple baseline; can be improved)
        lines = [ln.strip() for ln in extracted_text.splitlines() if ln.strip()]
        anchors = []
        for ln in lines:
            if any(tok in ln.lower() for tok in ["kết luận", "=>", "suy ra", "vậy", "đáp số"]):
                anchors.append(ln)

        # Detect "uncertain" OCR markers
        unknowns = []
        for i, ln in enumerate(lines, start=1):
            if "??" in ln or "…" in ln or re.search(r"[^\x00-\x7F]", ln) is None:
                pass
            # if line too garbled, flag
            if len(re.findall(r"[A-Za-z0-9]", ln)) < max(3, len(ln)//6):
                unknowns.append(f"HumanFlag: line {i} too garbled -> '{ln[:30]}...'")

        return Reconstruction(lines=lines, anchors=anchors, unknowns=unknowns)

class AgentMinh:
    """Mine errors CORE-first. Evidence required."""
    def __init__(self, catalog: ErrorCatalog):
        self.catalog = catalog

    def detect(self, recon: Reconstruction) -> List[ErrorItem]:
        errors: List[ErrorItem] = []

        # Example heuristic rules (must be replaced with real rubric logic per topic)
        # 1) Missing diagram evidence (geometry)
        joined = "\n".join(recon.lines).lower()
        if "hình" not in joined and "vẽ" not in joined:
            errors.append(ErrorItem(
                code="D1",
                message="Thiếu/không có hình vẽ hoặc không thể xác định hình vẽ",
                severity="CORE",
                evidence=Evidence(snippet="(no diagram markers found)", location_hint="global", confidence=0.7),
                impact="major",
                deduct=4.0
            ))

        # 2) Catch 'viết tắt' but keep as FORM and low priority
        for idx, ln in enumerate(recon.lines, start=1):
            if re.search(r"\b(plg|cmt|gt|kl)\b", ln.lower()):
                errors.append(ErrorItem(
                    code="G2",
                    message="Viết tắt tùy tiện",
                    severity="FORM",
                    evidence=Evidence(snippet=ln, location_hint=f"line {idx}", confidence=0.9),
                    impact="minor",
                    deduct=0.25
                ))

        # TODO: Add CORE logic detectors:
        # - wrong equivalence steps
        # - missing conditions
        # - incorrect theorem use
        # - inconsistent equalities
        # Each MUST attach snippet evidence

        return errors

class AgentTue:
    """5-pass cross-check; remove false positives; ensure no OCR-blame penalties."""
    def audit(self, recon: Reconstruction, candidates: List[ErrorItem]) -> Tuple[List[ErrorItem], List[str]]:
        verified: List[ErrorItem] = []
        removed: List[str] = []

        # Rule: if evidence confidence < 0.6 => not allowed to deduct (HumanFlag)
        for e in candidates:
            if e.evidence.confidence < 0.6:
                removed.append(f"Removed {e.code}: low evidence confidence")
                continue
            verified.append(e)

        # CORE-first filter: if any CORE errors exist, keep max 2 FORM errors
        core = [e for e in verified if e.severity == "CORE"]
        form = [e for e in verified if e.severity == "FORM"]
        if core:
            form = form[:2]
        verified = core + form

        # Anti OCR-blame: never deduct because text is garbled (handled as HumanFlag only)
        return verified, removed

class AgentTam:
    """Score + fill template; never create new LaTeX structure."""
    def score_and_fill(self, recon: Reconstruction, verified: List[ErrorItem], template: TemplateLock) -> GradeResult:
        human_flags = list(recon.unknowns)

        # Evidence gate: if no evidence snippet, convert to HumanFlag
        final_errors: List[ErrorItem] = []
        for e in verified:
            if not e.evidence.snippet or e.evidence.snippet.strip() == "":
                human_flags.append(f"HumanFlag: missing evidence for {e.code}")
                continue
            final_errors.append(e)

        score = 10.0
        for e in final_errors:
            score -= e.deduct
        score = max(0.0, round(score, 2))

        # Build table/error list text for placeholders (no structure change)
        error_lines = []
        for e in final_errors:
            error_lines.append(f"- {e.code}: {e.message} | Evidence: {e.evidence.location_hint}: {e.evidence.snippet}")

        kv = {
            "ERROR_LIST": "\n".join(error_lines) if error_lines else "- Không phát hiện lỗi có bằng chứng đủ mạnh.",
            "FINAL_SCORE": f"{score}",
            # Add more placeholders per main.tex of teacher
        }

        filled = template.fill(kv)
        return GradeResult(verified_errors=final_errors, human_flags=human_flags, score=score, filled_tex=filled)

# -----------------------------
# Orchestrator (4V10)
# -----------------------------
class V27TeacherEngine:
    def __init__(self, main_tex: str, danh_muc_loi_text: str):
        self.catalog = ErrorCatalog(danh_muc_loi_text)
        self.chinh = AgentChinh()
        self.minh = AgentMinh(self.catalog)
        self.tue  = AgentTue()

        # IMPORTANT: allowed placeholders must match exactly what exists in main.tex
        self.template = TemplateLock(main_tex, allowed_placeholders=[
            "ERROR_LIST", "FINAL_SCORE",
            # TODO: add all placeholders in main.tex (e.g., STUDENT_SUMMARY_TABLE, etc.)
        ])
        self.tam  = AgentTam()

    def grade(self, extracted_text: str) -> GradeResult:
        recon = self.chinh.reconstruct(extracted_text)
        candidates = self.minh.detect(recon)
        verified, removed = self.tue.audit(recon, candidates)
        # removed can be appended to human_flags if needed
        result = self.tam.score_and_fill(recon, verified, self.template)
        result.human_flags.extend([f"AuditNote: {x}" for x in removed])
        return result

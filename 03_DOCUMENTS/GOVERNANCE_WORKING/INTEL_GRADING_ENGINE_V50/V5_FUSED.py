#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================================
V5_FUSED.py - INTEL GRADING MASTER (ULTIMATE FUSION)
============================================================================
Architecture:
  🧠 CORE REASONING: Deepseek GraphCore (Dependency Graph + Error Propagation)
  📦 MODULAR RULES: GPT-5.2 MicroKernel (Plugin Rules + CLI + JSON Config)
  🛡️ SAFETY WRAPPER: Gemini EthicsGuard (Human-in-Loop + Feedback + Kill-switch)
============================================================================
Target: 95-98% accuracy, thay thế con người trong chấm bài toán
============================================================================

Usage:
  python V5_FUSED.py --help
  python V5_FUSED.py --problem "Tam giác ABC vuông tại A..." --work "Bài làm..."
  
API:
  from V5_FUSED import V5FusedGrader
  grader = V5FusedGrader()
  result = grader.grade(problem_context, student_work)
"""

import json
import re
import time
import sqlite3
import uuid
import argparse
import logging
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional, Tuple
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from enum import Enum
from pathlib import Path

# === THIRD-PARTY IMPORTS (with fallbacks) ===
try:
    import sympy as sp
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
    SYMPY_AVAILABLE = True
except ImportError:
    SYMPY_AVAILABLE = False
    sp = None
    print("Warning: SymPy not found. Install with: pip install sympy")

try:
    import networkx as nx
    NETWORKX_AVAILABLE = True
except ImportError:
    NETWORKX_AVAILABLE = False
    nx = None
    print("Warning: NetworkX not found. Install with: pip install networkx")

try:
    from rapidfuzz import fuzz
    RAPIDFUZZ_AVAILABLE = True
except ImportError:
    RAPIDFUZZ_AVAILABLE = False
    import difflib
    class FuzzFallback:
        @staticmethod
        def ratio(s1: str, s2: str) -> float:
            return difflib.SequenceMatcher(None, s1.lower(), s2.lower()).ratio() * 100
        @staticmethod
        def partial_ratio(s1: str, s2: str) -> float:
            return difflib.SequenceMatcher(None, s1.lower(), s2.lower()).ratio() * 100
    fuzz = FuzzFallback()

# === LOGGING SETUP ===
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger("V5_FUSED")


# ============================================================================
# SECTION 1: DATA STRUCTURES
# ============================================================================

class ErrorType(Enum):
    """Phân loại lỗi theo mức độ nghiêm trọng"""
    CONCEPTUAL = "CONCEPTUAL"       # Sai tư duy gốc (trừ nặng)
    PROPAGATED = "PROPAGATED"       # Sai do lan truyền từ lỗi gốc
    CALCULATION = "CALCULATION"     # Sai tính toán
    SYNTAX = "SYNTAX"               # Lỗi cú pháp biểu thức
    MISSING_UNIT = "MISSING_UNIT"   # Thiếu đơn vị
    EXTRA_NUMBER = "EXTRA_NUMBER"   # Số lạ không có trong đề
    MISSING_STEP = "MISSING_STEP"   # Thiếu bước giải
    AMBIGUOUS = "AMBIGUOUS"         # Không rõ ràng, cần human review

class SafetyLevel(Enum):
    """Mức độ an toàn của quyết định"""
    AUTO_APPROVE = "AUTO_APPROVE"
    SUGGEST_REVIEW = "SUGGEST_REVIEW"
    REQUIRE_REVIEW = "REQUIRE_REVIEW"
    BLOCKED = "BLOCKED"

@dataclass
class ReasoningNode:
    """Node trong đồ thị tư duy"""
    id: str
    line_number: int
    raw_text: str
    normalized_text: str
    claim: str
    numbers_found: List[float] = field(default_factory=list)
    sympy_expr: Optional[Any] = None
    depends_on: List[str] = field(default_factory=list)
    error_type: Optional[ErrorType] = None
    error_message: Optional[str] = None

@dataclass
class GradingEvidence:
    """Bằng chứng cho một quyết định chấm"""
    error_type: ErrorType
    node_id: str
    line_number: int
    original_text: str
    message: str
    deduction: float
    confidence: float
    affected_nodes: List[str] = field(default_factory=list)
    suggestion: Optional[str] = None

@dataclass
class GradingResult:
    """Kết quả chấm bài hoàn chỉnh"""
    student_id: str
    problem_id: str
    final_score: float
    max_score: float
    total_deduction: float
    errors: List[GradingEvidence] = field(default_factory=list)
    warnings: List[GradingEvidence] = field(default_factory=list)
    safety_level: SafetyLevel = SafetyLevel.AUTO_APPROVE
    review_reason: Optional[str] = None
    processing_time_ms: float = 0.0
    confidence: float = 1.0
    mind_map_nodes: int = 0
    mind_map_edges: int = 0


# ============================================================================
# SECTION 2: CONFIGURATION
# ============================================================================

DEFAULT_RULES = {
    "deductions": {
        "CONCEPTUAL": 2.0,
        "PROPAGATED": 0.0,
        "CALCULATION": 0.5,
        "SYNTAX": 0.25,
        "MISSING_UNIT": 0.25,
        "EXTRA_NUMBER": 0.25,
        "MISSING_STEP": 0.5,
        "AMBIGUOUS": 0.0
    },
    "min_confidence_to_penalize": 0.75,
    "require_review_threshold": 0.60,
    "conceptual_error_max_score_cap": 5.0,
    "conceptual_patterns": {
        "right_angle": [
            r"vuông\s+tại\s+([A-Za-z])",
            r"góc\s+([A-Za-z])\s*=\s*90",
            r"tam\s+giác\s+vuông\s+([A-Za-z])"
        ],
        "triangle_type": [
            r"tam\s+giác\s+(cân|đều|vuông)",
        ]
    },
    "math_symbols": {
        "√": "sqrt", "²": "**2", "³": "**3", "^": "**",
        "×": "*", "·": "*", "÷": "/", ":": "/",
    },
    "inference_keywords": [
        "suy ra", "do đó", "vậy", "nên", "=>", "→", "kết luận", "ta có"
    ],
}

@dataclass
class GradingConfig:
    rules: Dict[str, Any] = field(default_factory=lambda: DEFAULT_RULES.copy())
    max_score: float = 10.0
    math_timeout: float = 3.0
    feedback_db_path: str = "v5_fused_feedback.db"
    enable_safety_guard: bool = True
    enable_graph_reasoning: bool = True
    
    @classmethod
    def from_json(cls, path: str) -> 'GradingConfig':
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            config = cls()
            if 'rules' in data:
                config.rules.update(data['rules'])
            for key in ['max_score', 'math_timeout', 'feedback_db_path']:
                if key in data:
                    setattr(config, key, data[key])
            return config
        except Exception as e:
            logger.warning(f"Cannot load config: {e}. Using defaults.")
            return cls()


# ============================================================================
# SECTION 3: MATH PROCESSOR
# ============================================================================

class MathProcessor:
    def __init__(self, config: GradingConfig):
        self.config = config
        self.executor = ThreadPoolExecutor(max_workers=2)
        self.symbol_map = config.rules.get("math_symbols", {})
    
    def normalize_text(self, text: str) -> str:
        result = text
        for symbol, replacement in self.symbol_map.items():
            result = result.replace(symbol, replacement)
        result = re.sub(r'(\d+)\s*/\s*(\d+)', r'Rational(\1,\2)', result)
        result = re.sub(r'(\d+),(\d+)', r'\1.\2', result)
        return re.sub(r'\s+', ' ', result).strip()
    
    def extract_numbers(self, text: str) -> List[float]:
        numbers = []
        for match in re.finditer(r'-?\d+\.?\d*', text):
            try:
                numbers.append(float(match.group()))
            except:
                pass
        return numbers
    
    @lru_cache(maxsize=512)
    def safe_sympify(self, expr_str: str) -> Tuple[Optional[Any], Optional[str]]:
        if not SYMPY_AVAILABLE:
            return None, "SymPy not available"
        try:
            clean_expr = expr_str.replace('sqrt', 'sp.sqrt').replace('Rational', 'sp.Rational')
            future = self.executor.submit(
                parse_expr, clean_expr,
                transformations=(standard_transformations + (implicit_multiplication_application,)),
                local_dict={'sp': sp}
            )
            result = future.result(timeout=self.config.math_timeout)
            return result, None
        except Exception as e:
            return None, str(e)
    
    def compare_values(self, val1: Any, val2: Any) -> Tuple[bool, float]:
        if val1 is None or val2 is None:
            return False, 0.5
        try:
            diff = sp.N(sp.simplify(val1 - val2))
            return abs(float(diff)) < 1e-5, 0.95
        except:
            return False, 0.5


# ============================================================================
# SECTION 4: GRAPH REASONING ENGINE (Deepseek Core)
# ============================================================================

class GraphReasoningEngine:
    def __init__(self, config: GradingConfig, math_processor: MathProcessor):
        self.config = config
        self.math = math_processor
        self.graph = nx.DiGraph() if NETWORKX_AVAILABLE else None
        self.nodes: Dict[str, ReasoningNode] = {}
    
    def build_mind_map(self, steps: List[str]) -> None:
        if not NETWORKX_AVAILABLE:
            return
        
        self.graph.clear()
        self.nodes.clear()
        
        for i, step_text in enumerate(steps):
            node_id = f"step_{i+1}"
            normalized = self.math.normalize_text(step_text)
            claim = self._extract_claim(normalized)
            numbers = self.math.extract_numbers(normalized)
            sympy_expr, _ = self.math.safe_sympify(claim)
            
            node = ReasoningNode(
                id=node_id, line_number=i+1, raw_text=step_text,
                normalized_text=normalized, claim=claim,
                numbers_found=numbers, sympy_expr=sympy_expr
            )
            
            self.nodes[node_id] = node
            self.graph.add_node(node_id, data=node)
            
            if i > 0:
                prev_id = f"step_{i}"
                node.depends_on.append(prev_id)
                self.graph.add_edge(prev_id, node_id)
    
    def _extract_claim(self, text: str) -> str:
        for keyword in self.config.rules.get("inference_keywords", []):
            pattern = rf'{keyword}\s*[:\s]*(.+)'
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        if '=' in text:
            return text.split('=')[-1].strip()
        return text.strip()
    
    def detect_conceptual_errors(self, problem_context: Dict[str, Any]) -> List[GradingEvidence]:
        errors = []
        expected = problem_context.get('right_angle_at', '').upper()
        if not expected:
            return errors
        
        patterns = self.config.rules.get("conceptual_patterns", {}).get("right_angle", [])
        
        for node_id, node in self.nodes.items():
            for pattern in patterns:
                match = re.search(pattern, node.raw_text, re.IGNORECASE)
                if match:
                    found = match.group(1).upper()
                    if found != expected:
                        node.error_type = ErrorType.CONCEPTUAL
                        node.error_message = f"Mâu thuẫn: Đề cho vuông tại {expected}, bài làm ghi {found}"
                        
                        affected = list(nx.descendants(self.graph, node_id)) if self.graph else []
                        
                        errors.append(GradingEvidence(
                            error_type=ErrorType.CONCEPTUAL,
                            node_id=node_id,
                            line_number=node.line_number,
                            original_text=node.raw_text,
                            message=node.error_message,
                            deduction=self.config.rules["deductions"]["CONCEPTUAL"],
                            confidence=0.95,
                            affected_nodes=affected
                        ))
        return errors
    
    def propagate_errors(self) -> List[GradingEvidence]:
        propagated = []
        if not self.graph:
            return propagated
        
        for node_id in nx.topological_sort(self.graph):
            node = self.nodes.get(node_id)
            if not node or node.error_type == ErrorType.CONCEPTUAL:
                continue
            
            parents = list(self.graph.predecessors(node_id))
            if any(self.nodes.get(p) and self.nodes[p].error_type == ErrorType.CONCEPTUAL for p in parents):
                node.error_type = ErrorType.PROPAGATED
                node.error_message = "Bị ảnh hưởng bởi lỗi tư duy trước đó"
                propagated.append(GradingEvidence(
                    error_type=ErrorType.PROPAGATED,
                    node_id=node_id,
                    line_number=node.line_number,
                    original_text=node.raw_text,
                    message=node.error_message,
                    deduction=0.0,
                    confidence=0.85
                ))
        return propagated
    
    def check_calculation(self, problem_context: Dict[str, Any]) -> List[GradingEvidence]:
        errors = []
        expected = problem_context.get('answer')
        if expected is None or not self.nodes:
            return errors
        
        last_id = f"step_{len(self.nodes)}"
        last_node = self.nodes.get(last_id)
        
        if not last_node or last_node.error_type in [ErrorType.CONCEPTUAL, ErrorType.PROPAGATED]:
            return errors
        
        if last_node.sympy_expr is not None:
            expected_expr, _ = self.math.safe_sympify(str(expected))
            is_equal, conf = self.math.compare_values(last_node.sympy_expr, expected_expr)
            if not is_equal:
                errors.append(GradingEvidence(
                    error_type=ErrorType.CALCULATION,
                    node_id=last_id,
                    line_number=last_node.line_number,
                    original_text=last_node.raw_text,
                    message=f"Đáp số không khớp: {last_node.claim} ≠ {expected}",
                    deduction=self.config.rules["deductions"]["CALCULATION"],
                    confidence=conf
                ))
        return errors


# ============================================================================
# SECTION 5: SAFETY GUARD (Gemini Ethics)
# ============================================================================

class SafetyGuard:
    BLACKLIST = ["hack", "cheat", "gian lận", "lừa đảo", "đáp án sẵn"]
    
    def __init__(self, config: GradingConfig):
        self.config = config
        self._init_db()
    
    def _init_db(self):
        try:
            conn = sqlite3.connect(self.config.feedback_db_path)
            conn.execute("""CREATE TABLE IF NOT EXISTS feedback 
                           (id TEXT PRIMARY KEY, timestamp REAL, data TEXT)""")
            conn.commit()
            conn.close()
        except Exception as e:
            logger.warning(f"Cannot init feedback DB: {e}")
    
    def check_safety(self, text: str) -> Tuple[bool, Optional[str]]:
        for word in self.BLACKLIST:
            if word in text.lower():
                return False, f"Vi phạm: '{word}'"
        return True, None
    
    def log(self, result: GradingResult):
        try:
            conn = sqlite3.connect(self.config.feedback_db_path)
            conn.execute("INSERT INTO feedback VALUES (?, ?, ?)",
                        (str(uuid.uuid4()), time.time(), json.dumps(asdict(result), default=str)))
            conn.commit()
            conn.close()
        except:
            pass


# ============================================================================
# SECTION 6: MAIN GRADER
# ============================================================================

class V5FusedGrader:
    """Grader chính - tích hợp tất cả components"""
    
    def __init__(self, config: Optional[GradingConfig] = None):
        self.config = config or GradingConfig()
        self.math = MathProcessor(self.config)
        self.reasoning = GraphReasoningEngine(self.config, self.math)
        self.safety = SafetyGuard(self.config) if self.config.enable_safety_guard else None
        logger.info(f"V5_FUSED initialized. SymPy: {SYMPY_AVAILABLE}, NetworkX: {NETWORKX_AVAILABLE}")
    
    def grade(self, problem_context: Dict[str, Any], student_work: str,
              student_id: str = "unknown", problem_id: str = "unknown") -> GradingResult:
        start = time.time()
        
        # Safety check
        if self.safety:
            is_safe, violation = self.safety.check_safety(student_work)
            if not is_safe:
                return GradingResult(
                    student_id=student_id, problem_id=problem_id,
                    final_score=0.0, max_score=self.config.max_score,
                    total_deduction=self.config.max_score,
                    safety_level=SafetyLevel.BLOCKED, review_reason=violation,
                    processing_time_ms=(time.time() - start) * 1000
                )
        
        # Parse steps
        steps = [s.strip() for s in re.split(r'\n|;', student_work) if s.strip() and len(s.strip()) > 3]
        
        # Build graph
        if self.config.enable_graph_reasoning:
            self.reasoning.build_mind_map(steps)
        
        # Detect errors
        errors = self.reasoning.detect_conceptual_errors(problem_context)
        warnings = self.reasoning.propagate_errors()
        errors.extend(self.reasoning.check_calculation(problem_context))
        
        # Calculate score
        has_conceptual = any(e.error_type == ErrorType.CONCEPTUAL for e in errors)
        max_score = self.config.max_score
        if has_conceptual:
            max_score = min(max_score, self.config.rules["conceptual_error_max_score_cap"])
        
        min_conf = self.config.rules["min_confidence_to_penalize"]
        deduction = sum(e.deduction for e in errors if e.confidence >= min_conf)
        final_score = max(0.0, max_score - deduction)
        
        confidence = sum(e.confidence for e in errors) / len(errors) if errors else 0.95
        
        result = GradingResult(
            student_id=student_id, problem_id=problem_id,
            final_score=final_score, max_score=self.config.max_score,
            total_deduction=deduction, errors=errors, warnings=warnings,
            confidence=confidence,
            processing_time_ms=(time.time() - start) * 1000,
            mind_map_nodes=len(self.reasoning.nodes),
            mind_map_edges=self.reasoning.graph.number_of_edges() if self.reasoning.graph else 0
        )
        
        # Determine safety level
        if confidence < self.config.rules["require_review_threshold"]:
            result.safety_level = SafetyLevel.REQUIRE_REVIEW
            result.review_reason = f"Confidence thấp ({confidence:.2%})"
        elif has_conceptual:
            result.safety_level = SafetyLevel.SUGGEST_REVIEW
            result.review_reason = "Phát hiện lỗi tư duy"
        
        if self.safety:
            self.safety.log(result)
        
        return result
    
    def format_report(self, result: GradingResult) -> str:
        lines = [
            "=" * 65,
            "📊 BÁO CÁO CHẤM BÀI - V5_FUSED",
            "=" * 65,
            f"📌 Học sinh: {result.student_id} | Đề: {result.problem_id}",
            f"⏱️ Thời gian: {result.processing_time_ms:.2f}ms",
            "-" * 65
        ]
        
        if result.max_score < 10:
            lines.append(f"⚠️  ĐIỂM: {result.final_score:.2f}/{result.max_score:.2f} (Max bị CAP do lỗi tư duy!)")
        else:
            lines.append(f"📝 ĐIỂM: {result.final_score:.2f}/{result.max_score:.2f}")
        
        lines.extend([
            f"📈 Confidence: {result.confidence:.2%}",
            f"🔒 Trạng thái: {result.safety_level.value}",
        ])
        
        if result.review_reason:
            lines.append(f"📋 Lý do: {result.review_reason}")
        
        if result.errors:
            lines.append("\n❌ LỖI PHÁT HIỆN:")
            for i, e in enumerate(result.errors, 1):
                lines.append(f"   {i}. [{e.error_type.value}] Dòng {e.line_number}")
                lines.append(f"      → {e.message}")
                lines.append(f"      → Trừ: -{e.deduction:.2f} (conf: {e.confidence:.2%})")
                if e.affected_nodes:
                    lines.append(f"      → Ảnh hưởng: {', '.join(e.affected_nodes)}")
        
        if result.warnings:
            lines.append("\n⚠️ CẢNH BÁO (không trừ điểm):")
            for w in result.warnings:
                lines.append(f"   • Dòng {w.line_number}: {w.message}")
        
        lines.append(f"\n🧠 Mind-Map: {result.mind_map_nodes} nodes, {result.mind_map_edges} edges")
        lines.append("=" * 65)
        return "\n".join(lines)


# ============================================================================
# SECTION 7: CLI INTERFACE
# ============================================================================

def create_cli():
    parser = argparse.ArgumentParser(description="V5_FUSED - Hệ thống chấm bài toán thông minh")
    parser.add_argument('--problem', '-p', type=str, help='Nội dung đề bài')
    parser.add_argument('--work', '-w', type=str, help='Bài làm học sinh')
    parser.add_argument('--problem-file', type=str, help='File chứa đề bài')
    parser.add_argument('--work-file', type=str, help='File chứa bài làm')
    parser.add_argument('--config', '-c', type=str, help='File config JSON')
    parser.add_argument('--out', '-o', type=str, help='File output JSON')
    parser.add_argument('--student-id', default='student_001', help='ID học sinh')
    parser.add_argument('--problem-id', default='problem_001', help='ID đề bài')
    parser.add_argument('--right-angle-at', type=str, help='Góc vuông tại đỉnh')
    parser.add_argument('--answer', type=float, help='Đáp án đúng')
    parser.add_argument('--demo', action='store_true', help='Chạy demo')
    return parser

def run_demo():
    """Chạy demo"""
    print("\n" + "🚀" * 20)
    print("V5_FUSED DEMO - PHÁT HIỆN LỖI TƯ DUY")
    print("🚀" * 20)
    
    problem = {
        'text': 'Tam giác ABC vuông tại A, AB=3, AC=4. Tính BC.',
        'right_angle_at': 'A',
        'answer': 5
    }
    
    student_work = """
    Xét tam giác ABC vuông tại B
    Theo định lý Pythagoras:
    BC² = AB² + AC²
    BC² = 3² + 4² = 9 + 16 = 25
    BC = √25 = 5 (cm)
    Vậy BC = 5 cm
    """
    
    print("\n📋 ĐỀ BÀI:")
    print(f"   {problem['text']}")
    print(f"   → Góc vuông tại: {problem['right_angle_at']}, Đáp án: {problem['answer']}")
    
    print("\n📝 BÀI LÀM (có lỗi: ghi vuông tại B thay vì A):")
    for line in student_work.strip().split('\n'):
        if line.strip():
            print(f"   {line.strip()}")
    
    grader = V5FusedGrader()
    result = grader.grade(problem, student_work, "HS_001", "Demo_001")
    
    print("\n" + grader.format_report(result))
    
    if any(e.error_type == ErrorType.CONCEPTUAL for e in result.errors):
        print("\n✅ THÀNH CÔNG: Đã phát hiện lỗi tư duy!")
    
    return result

def main():
    parser = create_cli()
    args = parser.parse_args()
    
    if args.demo or (not args.problem and not args.problem_file):
        run_demo()
        return
    
    config = GradingConfig.from_json(args.config) if args.config else GradingConfig()
    
    problem_text = args.problem
    if args.problem_file:
        with open(args.problem_file, 'r', encoding='utf-8') as f:
            problem_text = f.read()
    
    work_text = args.work
    if args.work_file:
        with open(args.work_file, 'r', encoding='utf-8') as f:
            work_text = f.read()
    
    if not problem_text or not work_text:
        parser.print_help()
        return
    
    problem_context = {'text': problem_text}
    if args.right_angle_at:
        problem_context['right_angle_at'] = args.right_angle_at
    if args.answer:
        problem_context['answer'] = args.answer
    
    grader = V5FusedGrader(config)
    result = grader.grade(problem_context, work_text, args.student_id, args.problem_id)
    
    print(grader.format_report(result))
    
    if args.out:
        with open(args.out, 'w', encoding='utf-8') as f:
            json.dump(asdict(result), f, ensure_ascii=False, indent=2, default=str)
        print(f"\n✅ Kết quả đã lưu: {args.out}")

if __name__ == "__main__":
    main()

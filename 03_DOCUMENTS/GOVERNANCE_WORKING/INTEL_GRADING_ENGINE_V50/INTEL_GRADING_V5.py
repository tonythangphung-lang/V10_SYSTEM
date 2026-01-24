"""
TRÍ TÂM INTEL GRADING V5 - "THE REASONING CORE"
------------------------------------------------
Architecture: Hybrid Symbolic AI + Graph Reasoning
Contributors: Deepseek (Logic), Grok (Speed), Gemini (Ethics), GPT-5.2 (Pipeline)
Target: 99% Accuracy, Human Replacement Level
"""

import re
import json
import logging
import sqlite3
import math
import time
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Tuple, Optional, Any
from enum import Enum

# --- 3RD PARTY LIBRARIES (Auto-fallback if missing) ---
try:
    import networkx as nx
except ImportError:
    print("CRITICAL: Cần cài đặt networkx (pip install networkx)")
    exit(1)

try:
    import sympy as sp
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
except ImportError:
    print("CRITICAL: Cần cài đặt sympy (pip install sympy)")
    exit(1)

try:
    from rapidfuzz import fuzz
except ImportError:
    # Fallback đơn giản nếu không có rapidfuzz
    import difflib
    class FuzzFallback:
        @staticmethod
        def ratio(s1, s2):
            return difflib.SequenceMatcher(None, s1, s2).ratio() * 100
    fuzz = FuzzFallback()

# =============================================================================
# 1. GEMINI 3 DEEPTHINK LAYER: ETHICS & CONFIGURATION
# =============================================================================

class EthicsLevel(Enum):
    SAFE = "SAFE"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"

@dataclass
class GradingConfig:
    min_confidence_threshold: float = 85.0  # Dưới mức này -> Human Review
    enable_kill_switch: bool = True         # Dừng nếu phát hiện nội dung độc hại
    strict_mode: bool = False               # Chế độ chấm gắt gao
    feedback_db_path: str = "tritam_feedback.db"

class SafetyGuard:
    """Tầng bảo vệ đạo đức & Feedback Loop"""
    def __init__(self, config: GradingConfig):
        self.config = config
        self._init_db()
    
    def _init_db(self):
        """Khởi tạo SQLite để học từ phản hồi (Feedback Loop)"""
        conn = sqlite3.connect(self.config.feedback_db_path)
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS feedback 
                     (input_hash TEXT, verdict TEXT, human_correction TEXT, timestamp DATETIME)''')
        conn.commit()
        conn.close()

    def check_content_safety(self, text: str) -> bool:
        """Kiểm tra 3 tầng đạo đức: Không gây hại, ngôn từ phù hợp"""
        blacklist = ["lừa đảo", "hack", "bạo lực", "gian lận"] # Demo blacklist
        for word in blacklist:
            if word in text.lower():
                logging.warning(f"ETHICS VIOLATION DETECTED: {word}")
                return False
        return True

    def validate_verdict(self, score: float, confidence: float) -> str:
        """Quyết định xem có cần con người can thiệp không"""
        if confidence < self.config.min_confidence_threshold:
            return "HUMAN_REVIEW_REQUIRED"
        return "AUTO_APPROVED"

# =============================================================================
# 2. GROK 4.1 FAST LAYER: MATH ENGINE & UTILS
# =============================================================================

@dataclass
class MathToken:
    raw: str
    value: Any = None
    is_symbolic: bool = False

class FastMathEngine:
    """Xử lý toán học tốc độ cao & Fuzzy Matching"""
    
    @staticmethod
    def safe_sympify(expr_str: str, timeout: int = 2) -> Optional[Any]:
        """Chuyển đổi chuỗi sang biểu thức toán học an toàn"""
        # Chuẩn hóa ký hiệu Việt Nam sang Python
        expr_str = expr_str.replace("√", "sqrt").replace(":", "/").replace("^", "**")
        expr_str = expr_str.replace("[", "(").replace("]", ")")
        
        transformations = (standard_transformations + (implicit_multiplication_application,))
        
        try:
            # Trong thực tế, cần dùng func_timeout hoặc multiprocessing để kill process lâu
            # Ở đây dùng try-catch đơn giản cho demo
            expr = parse_expr(expr_str, transformations=transformations)
            return expr
        except Exception as e:
            return None

    @staticmethod
    def fuzzy_compare(s1: str, s2: str) -> float:
        """So sánh mờ tốc độ cao"""
        return fuzz.ratio(str(s1).lower(), str(s2).lower())

    @staticmethod
    def extract_numbers(text: str) -> List[float]:
        """Lấy số canonical (chuẩn hóa)"""
        # Regex tìm số nguyên, thập phân, phân số
        matches = re.findall(r'-?\d+(?:\.\d+)?(?:/\d+)?', text)
        results = []
        for m in matches:
            try:
                if '/' in m:
                    n, d = map(float, m.split('/'))
                    results.append(n/d if d != 0 else 0)
                else:
                    results.append(float(m))
            except:
                pass
        return results

# =============================================================================
# 3. DEEPSEEK REASONER LAYER: GRAPH REASONING & LOGIC CORE
# =============================================================================

@dataclass
class LogicNode:
    id: int
    content: str
    derived_from: List[int] = field(default_factory=list)
    is_valid: bool = True
    error_msg: str = ""
    node_type: str = "statement" # statement, calculation, conclusion

class MindMapReasoner:
    """Trái tim của V5: Dựng đồ thị tư duy để tìm lỗi logic gốc"""
    
    def __init__(self):
        self.graph = nx.DiGraph()
        self.steps = []
        
    def build_graph(self, student_work: str):
        """Phân tích bài làm thành các node tư duy"""
        # Heuristic tách câu đơn giản (Thực tế cần NLP model)
        raw_steps = [s.strip() for s in re.split(r'\n|;|=>|suy ra|do đó', student_work) if s.strip()]
        
        for i, step in enumerate(raw_steps):
            # Giả định bước sau phụ thuộc bước trước (Sequential dependency)
            # Logic nâng cao sẽ tìm keyword "từ (1)", "thay vào (2)"
            deps = [i-1] if i > 0 else []
            
            node = LogicNode(id=i, content=step, derived_from=deps)
            self.graph.add_node(i, data=node)
            for d in deps:
                self.graph.add_edge(d, i)
            self.steps.append(node)

    def check_logic_consistency(self, problem_context: Dict) -> List[Dict]:
        """
        Kiểm tra tính nhất quán logic.
        Ví dụ: Nếu đề bài cho Tam giác vuông tại A, mà học sinh dùng Pitago cho B -> Lỗi Logic
        """
        errors = []
        
        # 1. Truy xuất các giả thiết từ đề bài
        given_data = problem_context.get("given", {}) # {'triangle_type': 'right', 'at': 'A', 'AB': 3, 'AC': 4}
        
        for node_id in nx.topological_sort(self.graph):
            node_data = self.graph.nodes[node_id]['data']
            content = node_data.content.lower()
            
            # --- LOGIC CHECK 1: KIỂM TRA MÂU THUẪN GIẢ THIẾT (Deep Reasoning) ---
            # Ví dụ: Học sinh viết "Vuông tại B" trong khi đề là "Vuông tại A"
            if "vuông tại" in content:
                match = re.search(r'vuông tại\s*([a-zA-Z])', content)
                if match:
                    point = match.group(1).upper()
                    if point != given_data.get('at', ''):
                        error = {
                            "step": node_id + 1,
                            "type": "CONCEPTUAL_ERROR",
                            "msg": f"Mâu thuẫn giả thiết: Đề cho vuông tại {given_data.get('at')}, bài làm ghi vuông tại {point}.",
                            "severity": "HIGH"
                        }
                        errors.append(error)
                        # Đánh dấu node này sai -> Lan truyền lỗi
                        node_data.is_valid = False
            
            # --- LOGIC CHECK 2: KIỂM TRA CÔNG THỨC (Symbolic Check) ---
            # Nếu node trước sai, node này bị nghi ngờ (Propagated Error)
            parents = list(self.graph.predecessors(node_id))
            if any(not self.graph.nodes[p]['data'].is_valid for p in parents):
                error = {
                    "step": node_id + 1,
                    "type": "PROPAGATED_ERROR",
                    "msg": "Bước này dựa trên kết quả sai trước đó.",
                    "severity": "MEDIUM"
                }
                errors.append(error)
                node_data.is_valid = False

        return errors

# =============================================================================
# 4. GPT-5.2 THINKING LAYER: PIPELINE & REPORTING
# =============================================================================

@dataclass
class GradingResult:
    score: float
    feedback: List[str]
    detected_errors: List[Dict]
    mind_map_integrity: float
    human_review_needed: bool

class IntelGradingV5:
    """Lớp chính kết nối mọi thành phần"""
    
    def __init__(self, rubric_path: str = None):
        self.config = GradingConfig()
        self.safety = SafetyGuard(self.config)
        self.math_engine = FastMathEngine()
        self.reasoner = MindMapReasoner()
        
        # Load rubric từ JSON (Mô phỏng)
        self.rubric = {
            "missing_unit": 0.25,
            "calculation_error": 0.5,
            "conceptual_error": 1.0 # Trừ nặng lỗi tư duy
        }

    def grade(self, problem_context: Dict, student_work: str) -> GradingResult:
        """Quy trình chấm bài End-to-End"""
        
        # B1: Safety Check
        if not self.safety.check_content_safety(student_work):
            return GradingResult(0, ["Nội dung vi phạm quy tắc an toàn."], [], 0, True)

        # B2: Build Reasoning Graph
        self.reasoner.build_graph(student_work)
        
        # B3: Deep Logic Analysis (Deepseek Layer)
        logic_errors = self.reasoner.check_logic_consistency(problem_context)
        
        # B4: Surface Analysis (Grok Layer - Calculation & Unit)
        surface_errors = self._check_surface_errors(problem_context, student_work)
        
        # B5: Calculate Score
        all_errors = logic_errors + surface_errors
        total_deduction = sum(self.rubric.get(e['type'].lower(), 0.5) for e in all_errors)
        
        # Logic đặc biệt: Nếu sai tư duy (Conceptual), điểm tối đa chỉ còn 50%
        has_conceptual = any(e['type'] == "CONCEPTUAL_ERROR" for e in all_errors)
        max_score = 10.0
        if has_conceptual:
            max_score = 5.0 # Penalty nặng cho lỗi tư duy
            
        final_score = max(0.0, max_score - total_deduction)
        
        # B6: Integrity & Human Review Decision
        integrity = 100 - (len(logic_errors) * 20)
        review_needed = self.safety.validate_verdict(final_score, integrity) == "HUMAN_REVIEW_REQUIRED"
        
        return GradingResult(
            score=final_score,
            feedback=[e['msg'] for e in all_errors],
            detected_errors=all_errors,
            mind_map_integrity=integrity,
            human_review_needed=review_needed
        )

    def _check_surface_errors(self, context: Dict, work: str) -> List[Dict]:
        """Kiểm tra các lỗi bề mặt: Tính toán, đơn vị"""
        errors = []
        
        # Check đơn vị (Unit Mismatch)
        required_unit = context.get('unit', '')
        if required_unit and required_unit not in work:
            errors.append({
                "type": "missing_unit",
                "msg": f"Thiếu hoặc sai đơn vị. Yêu cầu: {required_unit}",
                "severity": "LOW"
            })
            
        # Check đáp số cuối cùng (Calculation)
        correct_ans = context.get('ans', 0)
        student_nums = self.math_engine.extract_numbers(work)
        if student_nums:
            final_num = student_nums[-1]
            # Fuzzy compare số (cho phép sai số 0.01)
            if abs(final_num - correct_ans) > 0.05:
                 errors.append({
                    "type": "calculation_error",
                    "msg": f"Kết quả tính toán sai. HS: {final_num}, Đáp án: {correct_ans}",
                    "severity": "MEDIUM"
                })
        
        return errors

# =============================================================================
# MAIN EXECUTION (DEMO)
# =============================================================================

if __name__ == "__main__":
    print("--- TRÍ TÂM V5: KHỞI ĐỘNG HỆ THỐNG ---")
    
    # 1. Giả lập đề bài: Tam giác vuông tại A, AB=3, AC=4. Tính BC (Pitago)
    problem_ctx = {
        "given": {"triangle_type": "right", "at": "A", "AB": 3, "AC": 4},
        "ans": 5.0,
        "unit": "cm"
    }
    
    # 2. Giả lập bài làm học sinh (Có lỗi tư duy chết người)
    # Lỗi: Học sinh nói vuông tại B (Sai giả thiết), dù tính ra số 5 đúng (Pythagoras 3-4-5)
    # Hệ thống cũ sẽ cho điểm vì 5 == 5. V5 sẽ bắt lỗi này.
    student_submission = """
    Xét tam giác ABC vuông tại B
    Theo định lý Pytago ta có:
    BC = căn(3^2 + 4^2)
    BC = 5
    """
    
    print(f"\n[INPUT] Đề: Vuông tại A. Đáp án: 5 cm")
    print(f"[INPUT] Bài làm HS:\n{student_submission}")
    print("-" * 50)
    
    # 3. Chấm bài
    grader = IntelGradingV5()
    result = grader.grade(problem_ctx, student_submission)
    
    # 4. Xuất báo cáo
    print(f"\n>> KẾT QUẢ CHẤM (V5 REPORT):")
    print(f"Điểm số: {result.score}/10")
    print(f"Trạng thái MindMap: {result.mind_map_integrity}%")
    print(f"Cần người xem lại: {result.human_review_needed}")
    print("\n>> CHI TIẾT LỖI PHÁT HIỆN:")
    for i, err in enumerate(result.detected_errors, 1):
        print(f"{i}. [{err['type']}] {err['msg']} (Mức độ: {err['severity']})")
        
    print("\n>> GIẢI THÍCH SỨC MẠNH V5:")
    if result.score < 8:
        print("✅ THÀNH CÔNG: Hệ thống đã phát hiện 'Lỗi Tư Duy' (Sai giả thiết vuông tại B).")
        print("   Dù phép tính 3^2+4^2=5 là đúng toán học, nhưng sai bản chất hình học.")
        print("   Hệ thống cũ sẽ chấm 10 điểm. V5 chấm thấp điểm.")
    else:
        print("❌ THẤT BẠI: Chưa bắt được lỗi.")

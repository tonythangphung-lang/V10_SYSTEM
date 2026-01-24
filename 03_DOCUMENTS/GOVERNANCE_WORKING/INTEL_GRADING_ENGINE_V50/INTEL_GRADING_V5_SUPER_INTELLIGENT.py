# ============================================================================
# INTEL_GRADING_V5_SUPER_INTELLIGENT.py
# Version: 5.0.0
# Core Contributors: GPT-5.2, Gemini 3, Deepseek, Grok 4.1
# Goal: Thay thế hoàn toàn con người trong chấm bài với độ chính xác >98%
# ============================================================================

import json
import re
import sqlite3
import asyncio
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional, Tuple, Any, Set
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import sympy as sp
import networkx as nx
from rapidfuzz import fuzz, process
import numpy as np

# ============================================================================
# MODULE 1: CORE ARCHITECTURE & DATACLASSES (GPT-5.2 Thinking)
# ============================================================================

@dataclass
class ReasoningNode:
    """Node trong bản đồ tư duy - Đại diện một bước giải"""
    id: str
    content: str
    claim: str  # Khẳng định chính của bước
    depends_on: List[str]  # IDs của các node tiền đề
    confidence: float = 1.0
    error_type: Optional[str] = None
    evidence: Optional[str] = None
    line_number: int = 0

@dataclass
class GradingEvidence:
    """Bằng chứng cho một lỗi/phán quyết"""
    error_type: str
    location: str  # line:col hoặc node_id
    original_text: str
    normalized_form: str
    expected_value: Optional[str] = None
    actual_value: Optional[str] = None
    confidence: float = 0.95
    suggestion: Optional[str] = None
    chain_effect: List[str] = None  # Các bước bị ảnh hưởng

@dataclass
class GradingResult:
    """Kết quả chấm bài hoàn chỉnh"""
    student_id: str
    problem_id: str
    final_score: float
    breakdown: Dict[str, float]  # rubric_category -> điểm
    errors: List[GradingEvidence]
    warnings: List[GradingEvidence]
    mind_map: nx.DiGraph
    processing_time: float
    confidence: float  # Độ tin cậy tổng
    human_review_needed: bool = False
    review_reason: Optional[str] = None

class IntelGraderV5:
    """Core engine - Kiến trúc modular với 6 thành phần chính"""
    
    def __init__(self, config_path: str = "config_v5.json"):
        self.config = self._load_config(config_path)
        self._init_components()
        self._setup_feedback_db()
        
    def _init_components(self):
        """Khởi tạo tất cả modules"""
        self.ocr_normalizer = OCRNormalizer(self.config['ocr'])
        self.math_processor = MathProcessor(self.config['math'])
        self.reasoning_engine = ReasoningEngine(self.config['reasoning'])
        self.redteam_analyzer = RedTeamAnalyzer(self.config['redteam'])
        self.scoring_engine = ScoringEngine(self.config['scoring'])
        self.report_generator = ReportGenerator(self.config['reporting'])
        
    def _load_config(self, path: str) -> Dict:
        """Tải cấu hình từ JSON"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict:
        """Config mặc định khi không có file"""
        return {
            "version": "5.0.0",
            "ocr": {"confidence_threshold": 0.8},
            "math": {"timeout": 5, "max_workers": 4},
            "reasoning": {"graph_enabled": True},
            "redteam": {"debate_enabled": True, "llm_fallback": False},
            "scoring": {"auto_adjust": True},
            "reporting": {"latex_enabled": True}
        }

# ============================================================================
# MODULE 2: OCR & MATH PROCESSING (Grok 4.1 Fast)
# ============================================================================

class OCRNormalizer:
    """Xử lý OCR noisy và chuẩn hóa ký hiệu toán học"""
    
    VIETNAMESE_MATH_SYMBOLS = {
        '√': 'sqrt', '²': '**2', '³': '**3', '^': '**',
        '×': '*', '·': '*', '÷': '/', '∠': 'angle',
        '∆': 'Delta', 'Δ': 'Delta', 'π': 'pi',
        '≈': '~', '≠': '!=', '≤': '<=', '≥': '>=',
        '∈': 'in', '⊂': 'subset', '∪': 'union', '∩': 'intersection'
    }
    
    def __init__(self, config: Dict):
        self.confidence_threshold = config.get('confidence_threshold', 0.8)
        self._setup_patterns()
        
    def _setup_patterns(self):
        """Compile regex patterns cho hiệu suất"""
        self.fraction_pattern = re.compile(r'(\d+)\s*/\s*(\d+)')
        self.mixed_fraction_pattern = re.compile(r'(\d+)\s*(\d+)/(\d+)')
        self.percentage_pattern = re.compile(r'(\d+(?:\.\d+)?)\s*%')
        self.unit_pattern = re.compile(r'(\d+(?:\.\d+)?)\s*(km|m|cm|mm|g|kg|s|h|deg|°)')
        
    def normalize(self, text: str, ocr_confidence: float = 1.0) -> str:
        """Chuẩn hóa văn bản từ OCR"""
        if ocr_confidence < self.confidence_threshold:
            return self._conservative_normalize(text)
        
        # Thay thế ký hiệu toán học Việt Nam
        for symbol, replacement in self.VIETNAMESE_MATH_SYMBOLS.items():
            text = text.replace(symbol, replacement)
        
        # Chuẩn hóa phân số
        text = self._normalize_fractions(text)
        
        # Chuẩn hóa khoảng trắng
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def _conservative_normalize(self, text: str) -> str:
        """Chuẩn hóa bảo thủ khi OCR confidence thấp"""
        # Chỉ thực hiện thay thế cơ bản
        text = text.replace('^', '**').replace('√', 'sqrt')
        return text
    
    def _normalize_fractions(self, text: str) -> str:
        """Chuẩn hóa phân số thành Rational(a,b)"""
        # Hỗn số: 1 1/2 -> 1 + 1/2
        def replace_mixed(match):
            whole = match.group(1)
            num = match.group(2)
            den = match.group(3)
            return f"{whole} + {num}/{den}"
        
        text = self.mixed_fraction_pattern.sub(replace_mixed, text)
        
        # Phân số đơn giản: a/b -> Rational(a,b)
        def replace_simple(match):
            num = match.group(1)
            den = match.group(2)
            return f"Rational({num},{den})"
        
        text = self.fraction_pattern.sub(replace_simple, text)
        return text

class MathProcessor:
    """Xử lý toán học an toàn với timeout và caching"""
    
    def __init__(self, config: Dict):
        self.timeout = config.get('timeout', 5)
        self.max_workers = config.get('max_workers', 4)
        self.executor = ThreadPoolExecutor(max_workers=self.max_workers)
        
    @lru_cache(maxsize=1000)
    def safe_sympify(self, expression: str) -> Optional[sp.Expr]:
        """Sympify an toàn với timeout và error handling"""
        try:
            # Clean expression trước khi parse
            clean_expr = self._clean_expression(expression)
            
            # Thực thi với timeout
            future = self.executor.submit(sp.sympify, clean_expr)
            return future.result(timeout=self.timeout)
        except Exception as e:
            # Fallback: thử numeric evaluation
            try:
                return sp.nsimplify(expression)
            except:
                return None
    
    def _clean_expression(self, expr: str) -> str:
        """Làm sạch biểu thức trước khi sympify"""
        # Thay thế các hàm không chuẩn
        replacements = {
            'sin': 'sp.sin',
            'cos': 'sp.cos',
            'tan': 'sp.tan',
            'log': 'sp.log',
            'ln': 'sp.log',
            'sqrt': 'sp.sqrt',
            'pi': 'sp.pi',
            'e': 'sp.E'
        }
        
        for old, new in replacements.items():
            expr = expr.replace(old, new)
        
        return expr
    
    def compare_expressions(self, expr1: str, expr2: str, 
                          tolerance: float = 1e-6) -> Tuple[bool, float]:
        """So sánh hai biểu thức với tolerance"""
        try:
            sym1 = self.safe_sympify(expr1)
            sym2 = self.safe_sympify(expr2)
            
            if sym1 is None or sym2 is None:
                return False, 0.0
            
            # Tính numeric difference
            diff = abs(float(sym1 - sym2))
            is_equal = diff < tolerance
            
            # Tính confidence dựa trên độ phức tạp
            complexity = max(len(str(sym1)), len(str(sym2)))
            confidence = max(0.9, 1.0 - (complexity * 0.01))
            
            return is_equal, confidence
            
        except Exception:
            return False, 0.5  # Default low confidence

# ============================================================================
# MODULE 3: REASONING ENGINE & MIND MAP (Deepseek Reasoner)
# ============================================================================

class ReasoningEngine:
    """Engine suy luận với bản đồ tư duy và dependency graph"""
    
    def __init__(self, config: Dict):
        self.graph_enabled = config.get('graph_enabled', True)
        self.mind_map = nx.DiGraph()
        self.nodes_by_line = {}
        
    def build_mind_map(self, steps: List[str]) -> nx.DiGraph:
        """Xây dựng đồ thị tư duy từ các bước giải"""
        self.mind_map.clear()
        self.nodes_by_line.clear()
        
        # Parse từng bước thành nodes
        for i, step_text in enumerate(steps):
            node_id = f"step_{i+1}"
            node = self._parse_step_to_node(step_text, i+1, node_id)
            
            self.mind_map.add_node(node_id, **asdict(node))
            self.nodes_by_line[i+1] = node_id
            
            # Xác định dependencies
            if i > 0:
                # Tìm dependencies dựa trên keyword và context
                deps = self._find_dependencies(node, list(self.mind_map.nodes(data=True)))
                for dep_id in deps:
                    self.mind_map.add_edge(dep_id, node_id)
        
        return self.mind_map
    
    def _parse_step_to_node(self, text: str, line_num: int, node_id: str) -> ReasoningNode:
        """Phân tích một bước thành ReasoningNode"""
        # Extract claim (khẳng định chính)
        claim = self._extract_claim(text)
        
        # Xác định error type nếu có
        error_type = self._detect_error_in_step(text)
        
        return ReasoningNode(
            id=node_id,
            content=text,
            claim=claim,
            depends_on=[],  # Sẽ được điền sau
            line_number=line_num,
            error_type=error_type
        )
    
    def _extract_claim(self, text: str) -> str:
        """Trích xuất khẳng định chính từ bước giải"""
        # Tìm các mẫu phổ biến
        patterns = [
            r'=>(.*)',  # Kết luận sau =>
            r'suy ra\s+(.*)',  # Suy ra
            r'vậy\s+(.*)',  # Vậy
            r'do đó\s+(.*)',  # Do đó
            r'kết luận\s+(.*)'  # Kết luận
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        # Fallback: lấy phần sau dấu "=" cuối cùng
        if '=' in text:
            parts = text.split('=')
            return parts[-1].strip()
        
        return text.strip()
    
    def _detect_error_in_step(self, text: str) -> Optional[str]:
        """Phát hiện lỗi tiềm ẩn trong một bước"""
        error_indicators = {
            'logic': ['vô lý', 'mâu thuẫn', 'trái với'],
            'math': ['chia cho 0', 'vô nghiệm', 'vô định'],
            'unit': ['thiếu đơn vị', 'sai đơn vị'],
            'assumption': ['giả sử sai', 'giả thiết sai']
        }
        
        for error_type, indicators in error_indicators.items():
            for indicator in indicators:
                if indicator in text.lower():
                    return error_type
        
        return None
    
    def _find_dependencies(self, current_node: ReasoningNode, 
                          existing_nodes: List[Tuple]) -> List[str]:
        """Tìm các node mà current_node phụ thuộc vào"""
        dependencies = []
        
        for node_id, node_data in existing_nodes:
            node = ReasoningNode(**node_data)
            
            # Kiểm tra reference: node hiện tại có tham chiếu đến node trước không?
            if self._is_referenced(current_node.content, node.claim):
                dependencies.append(node_id)
        
        return dependencies
    
    def _is_referenced(self, text: str, reference: str) -> bool:
        """Kiểm tra text có tham chiếu đến reference không"""
        # Sử dụng fuzzy matching cho việc so khớch reference
        if reference and len(reference) > 3:
            similarity = fuzz.partial_ratio(reference.lower(), text.lower())
            return similarity > 70  # Ngưỡng similarity
        
        return False
    
    def analyze_root_errors(self) -> List[Dict[str, Any]]:
        """Phân tích và tìm lỗi gốc trong đồ thị"""
        root_errors = []
        
        for node_id in self.mind_map.nodes():
            node_data = self.mind_map.nodes[node_id]
            node = ReasoningNode(**node_data)
            
            if node.error_type:
                # Tìm tất cả các node phụ thuộc vào node sai này
                affected_nodes = list(nx.descendants(self.mind_map, node_id))
                
                error_info = {
                    'root_node': node_id,
                    'root_claim': node.claim,
                    'error_type': node.error_type,
                    'line_number': node.line_number,
                    'affected_nodes': affected_nodes,
                    'propagation_depth': len(affected_nodes)
                }
                
                root_errors.append(error_info)
        
        return root_

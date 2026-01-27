# ============================================
# FILE 2: utils/math_verifier.py
# ============================================

"""
MATH VERIFIER - Kiểm tra toán học bằng SymPy
Tinh Hoa 10: Safe SymPy (kiểm tra toán)
"""

import sympy as sp
import re
from typing import Dict, List, Tuple, Optional, Union
from dataclasses import dataclass

@dataclass
class MathVerificationResult:
    is_correct: bool
    similarity: float
    error_message: str = ""
    sympy_expression: Optional[sp.Expr] = None
    student_expression: Optional[sp.Expr] = None
    is_syntax_error: bool = False

class SafeSymPyVerifier:
    """
    KIỂM TRA TOÁN HỌC AN TOÀN VỚI SYMPY
    
    ĐẶC BIỆT:
    - Kiểm tra biểu thức toán học
    - So sánh nghiệm
    - Phát hiện lỗi cú pháp
    - Safe evaluation (không chạy mã độc)
    """
    
    def __init__(self):
        # Ký hiệu toán học được phép
        self.allowed_symbols = {
            'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 
            'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
            'u', 'v', 'w', 'α', 'β', 'γ', 'θ', 'π', '∞'
        }
        
        # Hàm toán học được phép
        self.allowed_functions = {
            'sin', 'cos', 'tan', 'cot', 'sec', 'csc',
            'asin', 'acos', 'atan', 'acot', 'asec', 'acsc',
            'sinh', 'cosh', 'tanh', 'coth',
            'asinh', 'acosh', 'atanh', 'acoth',
            'exp', 'log', 'ln', 'sqrt', 'abs'
        }
        
        # Toán tử được phép
        self.allowed_operators = {
            '+', '-', '*', '/', '**', '^', '=', '!=', '<', '>', '<=', '>='
        }
    
    def verify_expression(self, student_expr: str, expected_expr: str, 
                         variables: List[str] = None) -> MathVerificationResult:
        """
        KIỂM TRA BIỂU THỨC TOÁN HỌC
        
        Args:
            student_expr: Biểu thức của học sinh
            expected_expr: Biểu thức đúng (từ ADN)
            variables: Danh sách biến (nếu có)
            
        Returns:
            MathVerificationResult
        """
        
        try:
            # BƯỚC 1: Chuẩn hóa biểu thức
            student_clean = self._normalize_expression(student_expr)
            expected_clean = self._normalize_expression(expected_expr)
            
            # BƯỚC 2: Kiểm tra an toàn
            safety_check = self._safety_check(student_clean)
            if not safety_check["is_safe"]:
                return MathVerificationResult(
                    is_correct=False,
                    similarity=0.0,
                    error_message=f"Biểu thức không an toàn: {safety_check['reason']}",
                    is_syntax_error=True
                )
            
            # BƯỚC 3: Parse bằng SymPy
            sympy_student = self._safe_sympify(student_clean, variables)
            sympy_expected = self._safe_sympify(expected_clean, variables)
            
            if sympy_student is None or sympy_expected is None:
                return MathVerificationResult(
                    is_correct=False,
                    similarity=0.0,
                    error_message="Không thể parse biểu thức",
                    is_syntax_error=True
                )
            
            # BƯỚC 4: So sánh
            try:
                # Thử simplify và so sánh
                simplified_diff = sp.simplify(sympy_student - sympy_expected)
                is_equal = simplified_diff == 0
                
                # Tính độ tương đồng (fallback nếu không so sánh được)
                similarity = self._calculate_similarity(student_clean, expected_clean)
                
                return MathVerificationResult(
                    is_correct=bool(is_equal),
                    similarity=similarity,
                    sympy_expression=sympy_expected,
                    student_expression=sympy_student
                )
                
            except Exception as e:
                # Fallback: so sánh chuỗi đã chuẩn hóa
                similarity = self._calculate_similarity(student_clean, expected_clean)
                is_correct = similarity > 0.95
                
                return MathVerificationResult(
                    is_correct=is_correct,
                    similarity=similarity,
                    error_message=f"SymPy comparison failed: {str(e)}",
                    sympy_expression=sympy_expected,
                    student_expression=sympy_student
                )
                
        except Exception as e:
            return MathVerificationResult(
                is_correct=False,
                similarity=0.0,
                error_message=f"Verification error: {str(e)}",
                is_syntax_error=True
            )
    
    def verify_equation_solution(self, student_solution: str, expected_solution: str,
                               equation: str = None) -> MathVerificationResult:
        """
        KIỂM TRA NGHIỆM PHƯƠNG TRÌNH
        
        Args:
            student_solution: Nghiệm của học sinh (vd: "x = 2")
            expected_solution: Nghiệm đúng (vd: "x = 2")
            equation: Phương trình gốc (nếu có)
        """
        
        try:
            # Trích xuất giá trị từ nghiệm
            student_value = self._extract_value_from_solution(student_solution)
            expected_value = self._extract_value_from_solution(expected_solution)
            
            if student_value is None or expected_value is None:
                similarity = self._calculate_similarity(student_solution, expected_solution)
                return MathVerificationResult(
                    is_correct=False,
                    similarity=similarity,
                    error_message="Không thể trích xuất giá trị nghiệm"
                )
            
            # So sánh số
            if isinstance(student_value, (int, float)) and isinstance(expected_value, (int, float)):
                is_correct = abs(student_value - expected_value) < 1e-9
                similarity = 1.0 if is_correct else 0.0
            else:
                # So sánh chuỗi cho nghiệm phức tạp
                similarity = self._calculate_similarity(str(student_value), str(expected_value))
                is_correct = similarity > 0.95
            
            # Nếu có phương trình, kiểm tra thay nghiệm
            if equation and is_correct:
                verification = self._verify_by_substitution(equation, student_value)
                if not verification["is_correct"]:
                    is_correct = False
                    error_message = verification.get("error", "Nghiệm không thỏa mãn phương trình")
            
            return MathVerificationResult(
                is_correct=is_correct,
                similarity=similarity,
                error_message="" if is_correct else "Nghiệm không chính xác"
            )
            
        except Exception as e:
            return MathVerificationResult(
                is_correct=False,
                similarity=0.0,
                error_message=f"Solution verification error: {str(e)}"
            )
    
    def check_derivation_step(self, step_from: str, step_to: str, 
                            rule: str = None) -> MathVerificationResult:
        """
        KIỂM TRA BƯỚC BIẾN ĐỔI
        
        Args:
            step_from: Biểu thức trước biến đổi
            step_to: Biểu thức sau biến đổi
            rule: Quy tắc biến đổi (nếu biết)
        """
        
        try:
            # Chuẩn hóa
            from_clean = self._normalize_expression(step_from)
            to_clean = self._normalize_expression(step_to)
            
            # Parse
            expr_from = self._safe_sympify(from_clean)
            expr_to = self._safe_sympify(to_clean)
            
            if expr_from is None or expr_to is None:
                similarity = self._calculate_similarity(from_clean, to_clean)
                return MathVerificationResult(
                    is_correct=False,
                    similarity=similarity,
                    error_message="Không thể parse biểu thức",
                    is_syntax_error=True
                )
            
            # Kiểm tra equivalence
            try:
                simplified = sp.simplify(expr_from - expr_to)
                is_equivalent = simplified == 0
            except:
                # Fallback
                is_equivalent = False
            
            # Tính similarity
            similarity = self._calculate_similarity(from_clean, to_clean)
            
            # Áp dụng rule-based checking nếu có rule
            if rule and not is_equivalent:
                is_equivalent = self._apply_rule_check(expr_from, expr_to, rule)
            
            return MathVerificationResult(
                is_correct=bool(is_equivalent),
                similarity=similarity,
                sympy_expression=expr_to,
                student_expression=expr_from,
                error_message="" if is_equivalent else "Bước biến đổi không tương đương"
            )
            
        except Exception as e:
            return MathVerificationResult(
                is_correct=False,
                similarity=0.0,
                error_message=f"Derivation check error: {str(e)}",
                is_syntax_error=True
            )
    
    def _normalize_expression(self, expr: str) -> str:
        """Chuẩn hóa biểu thức toán học"""
        
        if not expr:
            return ""
        
        # Thay thế ký hiệu toán học
        replacements = {
            '×': '*',
            '÷': '/',
            '^': '**',
            'π': 'pi',
            '√': 'sqrt',
            '∫': 'integrate',
            '∑': 'sum',
            '∏': 'product',
            '∈': 'in',
            '∞': 'oo',
        }
        
        for old, new in replacements.items():
            expr = expr.replace(old, new)
        
        # Chuẩn hóa khoảng trắng quanh toán tử
        operators = ['+', '-', '*', '/', '**', '=', '!=', '<', '>', '<=', '>=']
        for op in operators:
            expr = re.sub(r'\s*' + re.escape(op) + r'\s*', f' {op} ', expr)
        
        # Xóa khoảng trắng thừa
        expr = re.sub(r'\s+', ' ', expr).strip()
        
        # Chuẩn hóa hàm số: sin(x) → sin(x)
        func_patterns = [
            (r'sin\s*(\w+)', r'sin(\1)'),
            (r'cos\s*(\w+)', r'cos(\1)'),
            (r'tan\s*(\w+)', r'tan(\1)'),
            (r'ln\s*(\w+)', r'log(\1)'),
            (r'sqrt\s*(\w+)', r'sqrt(\1)'),
        ]
        
        for pattern, replacement in func_patterns:
            expr = re.sub(pattern, replacement, expr)
        
        return expr
    
    def _safety_check(self, expr: str) -> Dict:
        """Kiểm tra biểu thức có an toàn không"""
        
        # Blacklist các hàm/ký hiệu nguy hiểm
        dangerous_patterns = [
            r'__.*__',      # Magic methods
            r'exec\(',      # exec
            r'eval\(',      # eval
            r'open\(',      # File access
            r'import\s',    # Import
            r'\.\(',        # Method call
        ]
        
        for pattern in dangerous_patterns:
            if re.search(pattern, expr, re.IGNORECASE):
                return {"is_safe": False, "reason": f"Pattern matched: {pattern}"}
        
        # Kiểm tra ký tự lạ
        allowed_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+-*/.=<>()[]{}^! \t\n')
        for char in expr:
            if char not in allowed_chars:
                return {"is_safe": False, "reason": f"Invalid character: {char}"}
        
        return {"is_safe": True, "reason": ""}
    
    def _safe_sympify(self, expr: str, variables: List[str] = None) -> Optional[sp.Expr]:
        """Parse biểu thức an toàn với SymPy"""
        
        try:
            # Tạo locals an toàn
            safe_locals = {}
            
            # Thêm biến
            if variables:
                for var in variables:
                    safe_locals[var] = sp.symbols(var)
            
            # Thêm hằng số
            safe_locals.update({
                'pi': sp.pi,
                'e': sp.E,
                'oo': sp.oo,  # Vô cực
                'I': sp.I,    # Số ảo
            })
            
            # Thêm hàm số an toàn
            for func in self.allowed_functions:
                if hasattr(sp, func):
                    safe_locals[func] = getattr(sp, func)
            
            # Parse
            return sp.sympify(expr, locals=safe_locals)
            
        except Exception as e:
            # Fallback: thử parse đơn giản
            try:
                return sp.sympify(expr)
            except:
                return None
    
    def _calculate_similarity(self, str1: str, str2: str) -> float:
        """Tính độ tương đồng giữa hai chuỗi"""
        
        from difflib import SequenceMatcher
        
        if not str1 or not str2:
            return 0.0
        
        # Chuẩn hóa trước khi so sánh
        str1_norm = self._normalize_for_comparison(str1)
        str2_norm = self._normalize_for_comparison(str2)
        
        # Tính similarity
        return SequenceMatcher(None, str1_norm, str2_norm).ratio()
    
    def _normalize_for_comparison(self, text: str) -> str:
        """Chuẩn hóa cho việc so sánh"""
        
        # Chuyển về chữ thường
        text = text.lower()
        
        # Xóa khoảng trắng thừa
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Xóa dấu ngoặc không cần thiết
        text = text.replace('(', '').replace(')', '')
        
        return text
    
    def _extract_value_from_solution(self, solution: str) -> Optional[Union[int, float, str]]:
        """Trích xuất giá trị từ chuỗi nghiệm"""
        
        patterns = [
            r'=\s*([-+]?\d*\.?\d+)',          # = 2.5
            r'=\s*([-+]?\d+)',                # = 2
            r'x\s*=\s*([-+]?\d*\.?\d+)',      # x = 2.5
            r'y\s*=\s*([-+]?\d*\.?\d+)',      # y = 2.5
            r'(\d+\.?\d*)',                   # Chỉ số
        ]
        
        for pattern in patterns:
            match = re.search(pattern, solution)
            if match:
                value_str = match.group(1)
                try:
                    # Thử parse thành số
                    if '.' in value_str:
                        return float(value_str)
                    else:
                        return int(value_str)
                except:
                    return value_str
        
        return None
    
    def _verify_by_substitution(self, equation: str, value) -> Dict:
        """Kiểm tra nghiệm bằng cách thay vào phương trình"""
        
        try:
            # Chuẩn hóa phương trình
            eq_clean = self._normalize_expression(equation)
            
            # Parse phương trình (giả sử dạng expr = 0)
            expr = self._safe_sympify(eq_clean)
            
            if expr is None:
                return {"is_correct": False, "error": "Không thể parse phương trình"}
            
            # Tạo symbol cho biến (giả sử biến là x)
            x = sp.symbols('x')
            
            # Thay giá trị
            result = expr.subs(x, value)
            
            # Simplify và kiểm tra
            simplified = sp.simplify(result)
            
            is_correct = simplified == 0
            
            return {
                "is_correct": bool(is_correct),
                "result": str(simplified)
            }
            
        except Exception as e:
            return {
                "is_correct": False,
                "error": f"Substitution failed: {str(e)}"
            }
    
    def _apply_rule_check(self, expr_from: sp.Expr, expr_to: sp.Expr, rule: str) -> bool:
        """Áp dụng rule-based checking"""
        
        rule_checks = {
            "distribute": lambda e1, e2: self._check_distribution(e1, e2),
            "factor": lambda e1, e2: self._check_factoring(e1, e2),
            "simplify": lambda e1, e2: self._check_simplification(e1, e2),
            "solve": lambda e1, e2: self._check_solving(e1, e2),
        }
        
        checker = rule_checks.get(rule.lower())
        if checker:
            return checker(expr_from, expr_to)
        
        return False
    
    def _check_distribution(self, expr_from: sp.Expr, expr_to: sp.Expr) -> bool:
        """Kiểm tra phép phân phối"""
        try:
            # Thử expand cả hai và so sánh
            expanded_from = sp.expand(expr_from)
            expanded_to = sp.expand(expr_to)
            return sp.simplify(expanded_from - expanded_to) == 0
        except:
            return False
    
    def _check_factoring(self, expr_from: sp.Expr, expr_to: sp.Expr) -> bool:
        """Kiểm tra phép phân tích thành nhân tử"""
        try:
            # Thử factor cả hai và so sánh
            factored_from = sp.factor(expr_from)
            factored_to = sp.factor(expr_to)
            return sp.simplify(factored_from - factored_to) == 0
        except:
            return False
    
    def _check_simplification(self, expr_from: sp.Expr, expr_to: sp.Expr) -> bool:
        """Kiểm tra phép đơn giản hóa"""
        try:
            simplified_from = sp.simplify(expr_from)
            return sp.simplify(simplified_from - expr_to) == 0
        except:
            return False
    
    def _check_solving(self, expr_from: sp.Expr, expr_to: sp.Expr) -> bool:
        """Kiểm tra phép giải phương trình"""
        # Đây là complex check, tạm thời return False
        return False

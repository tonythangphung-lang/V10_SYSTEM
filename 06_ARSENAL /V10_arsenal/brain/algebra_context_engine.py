import re
import sympy as sp
from sympy import symbols, Eq, solve, simplify
from typing import Dict, List, Set, Tuple, Optional

class AlgebraicContextEngine:
    """
    Bộ não phân tích ngữ cảnh ĐẠI SỐ
    """
    
    def __init__(self):
        # Kiến thức đại số
        self.algebra_knowledge = self._load_algebra_knowledge()
        
        # Biến và phương trình đang theo dõi
        self.variable_registry = {}
        self.equation_registry = []
        
        # Cấu trúc bài toán
        self.problem_structure = {}
    
    def _load_algebra_knowledge(self) -> Dict:
        """Tải kiến thức đại số"""
        return {
            "expression_patterns": {
                "polynomial": r"([+-]?\d*[a-zA-Z]\^\d+|[+-]?\d*[a-zA-Z]|[+-]?\d+)",
                "equation": r"([^=]+)\s*=\s*([^=]+)",
                "inequality": r"([^<>]+)\s*([<>]=?)\s*([^<>]+)",
                "system": r"hệ phương trình|hệ pt|hpt",
                "quadratic": r"ax\^2\s*\+\s*bx\s*\+\s*c",
                "fraction": r"\\frac\{[^}]+\}\{[^}]+\}"
            },
            "common_variables": {
                "real_numbers": ["x", "y", "z", "t", "m", "n", "a", "b", "c"],
                "integers": ["k", "n", "m", "p", "q"],
                "complex": ["z", "w"],
                "parameters": ["m", "a", "b", "c", "k"]
            },
            "algebraic_operations": {
                "factorization": ["phân tích", "đưa về tích", "nhân tử"],
                "expansion": ["khai triển", "triển khai", "rút gọn"],
                "substitution": ["đặt ẩn phụ", "thế", "thay thế"],
                "inequality": ["bất đẳng thức", "CMR", "chứng minh"]
            },
            "function_patterns": {
                "linear": r"f\(x\)\s*=\s*ax\s*\+\s*b",
                "quadratic": r"f\(x\)\s*=\s*ax\^2\s*\+\s*bx\s*\+\s*c",
                "rational": r"f\(x\)\s*=\s*\\frac\{[^}]+\}\{[^}]+\}",
                "absolute": r"\|[^|]+\|",
                "sqrt": r"\\sqrt\{[^}]+\}"
            }
        }
    
    def analyze_algebraic_structure(self, text: str) -> Dict:
        """
        Phân tích cấu trúc bài toán đại số
        """
        # Bước 1: Trích xuất các thành phần
        components = self._extract_algebraic_components(text)
        
        # Bước 2: Nhận diện loại bài toán
        problem_type = self._classify_algebra_problem(text, components)
        
        # Bước 3: Phân tích biểu thức
        expressions = self._analyze_expressions(components["expressions"])
        
        # Bước 4: Xây dựng đồ thị phụ thuộc
        dependency_graph = self._build_dependency_graph(expressions)
        
        # Bước 5: Suy diễn ràng buộc
        constraints = self._infer_constraints(components, expressions)
        
        return {
            "components": components,
            "problem_type": problem_type,
            "expressions": expressions,
            "dependency_graph": dependency_graph,
            "constraints": constraints,
            "variables": self._extract_variables(expressions),
            "suggested_approach": self._suggest_solution_approach(problem_type, components)
        }
    
    def _extract_algebraic_components(self, text: str) -> Dict:
        """Trích xuất các thành phần đại số từ văn bản"""
        components = {
            "equations": [],
            "inequalities": [],
            "expressions": [],
            "variables": set(),
            "constants": set(),
            "functions": [],
            "conditions": []
        }
        
        # 1. Tìm phương trình
        equation_patterns = [
            r"([^=]+)\s*=\s*([^=]+)",  # x = y + 1
            r"([^:]+):\s*([^:]+)",     # Điều kiện: x > 0
            r"giải phương trình\s*([^\.]+)",  # giải phương trình x^2 + 1 = 0
            r"tìm\s+([^,]+)\s+sao cho\s+([^\.]+)"  # tìm x sao cho x^2 = 4
        ]
        
        for pattern in equation_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match.groups()) >= 2:
                    lhs, rhs = match.group(1).strip(), match.group(2).strip()
                    if self._looks_like_equation(lhs, rhs):
                        components["equations"].append({
                            "raw": match.group(0),
                            "lhs": lhs,
                            "rhs": rhs,
                            "type": "equation"
                        })
        
        # 2. Tìm bất phương trình
        inequality_pattern = r"([^<>]+)\s*([<>]=?)\s*([^<>]+)"
        for match in re.finditer(inequality_pattern, text):
            lhs, op, rhs = match.group(1).strip(), match.group(2), match.group(3).strip()
            components["inequalities"].append({
                "raw": match.group(0),
                "lhs": lhs,
                "operator": op,
                "rhs": rhs,
                "type": "inequality"
            })
        
        # 3. Trích xuất biểu thức đại số
        expr_pattern = r"([+-]?\d*\.?\d*[a-zA-Z]?\^?\d*[+-]*)"
        # Tìm các đoạn trông giống biểu thức
        potential_exprs = re.findall(r"[a-zA-Z][^\.\n]*[\+\-\*\/\^][^\.\n]*[a-zA-Z0-9]", text)
        
        for expr in potential_exprs:
            if self._is_algebraic_expression(expr):
                components["expressions"].append({
                    "raw": expr,
                    "simplified": self._simplify_expression(expr),
                    "variables": self._extract_vars_from_expr(expr)
                })
        
        # 4. Tìm hàm số
        function_pattern = r"(?:hàm số|f\(|g\(|h\()([^\)]+)\)"
        for match in re.finditer(function_pattern, text, re.IGNORECASE):
            func_def = match.group(0)
            components["functions"].append({
                "definition": func_def,
                "variables": self._extract_vars_from_expr(func_def)
            })
        
        # 5. Trích xuất biến và hằng
        all_text = ' '.join([c["raw"] for c in components["equations"] + components["inequalities"]] +
                           [c["raw"] for c in components["expressions"]])
        
        # Biến (chữ cái đơn)
        variables = re.findall(r'\b([a-zA-Z])\b(?![\^\(])', all_text)
        components["variables"] = set(variables)
        
        # Hằng số (số)
        constants = re.findall(r'\b(\d+\.?\d*)\b', all_text)
        components["constants"] = set(constants)
        
        # 6. Điều kiện bổ sung
        condition_keywords = ["điều kiện", "với", "sao cho", "biết rằng", "thỏa mãn"]
        for keyword in condition_keywords:
            if keyword in text.lower():
                # Lấy câu chứa từ khóa
                sentences = text.split('.')
                for sent in sentences:
                    if keyword in sent.lower():
                        components["conditions"].append(sent.strip())
        
        return components
    
    def _looks_like_equation(self, lhs: str, rhs: str) -> bool:
        """Kiểm tra xem có giống phương trình không"""
        # Có chứa biến
        has_var = any(c.isalpha() for c in lhs + rhs)
        
        # Có chứa toán tử
        has_ops = any(op in lhs + rhs for op in ['+', '-', '*', '/', '^'])
        
        return has_var or (has_ops and len(lhs + rhs) > 2)
    
    def _is_algebraic_expression(self, expr: str) -> bool:
        """Kiểm tra xem có phải biểu thức đại số không"""
        # Loại bỏ các trường hợp không phải
        if len(expr) < 3:
            return False
        
        # Không phải là câu thông thường
        common_words = ["và", "hoặc", "thì", "là", "của"]
        if any(word in expr.lower() for word in common_words):
            return False
        
        # Có chứa biến hoặc toán tử
        has_var = any(c.isalpha() for c in expr)
        has_op = any(op in expr for op in ['+', '-', '*', '/', '^', '='])
        
        return has_var or has_op
    
    def _extract_vars_from_expr(self, expr: str) -> Set[str]:
        """Trích xuất biến từ biểu thức"""
        # Tìm tất cả chữ cái đơn (trừ các hằng như e, pi)
        letters = re.findall(r'\b([a-df-z])\b', expr, re.IGNORECASE)
        
        # Loại bỏ các chữ cái đặc biệt
        specials = {'e', 'i', 'π', 'pi'}
        return {l for l in letters if l.lower() not in specials}
    
    def _simplify_expression(self, expr: str) -> str:
        """Đơn giản hóa biểu thức (cơ bản)"""
        try:
            # Chuyển đổi ký hiệu
            expr_clean = expr.replace('^', '**')
            
            # Sử dụng sympy nếu có thể
            x = symbols('x')
            simplified = simplify(expr_clean)
            return str(simplified)
        except:
            return expr
    
    def _classify_algebra_problem(self, text: str, components: Dict) -> str:
        """Phân loại bài toán đại số"""
        text_lower = text.lower()
        equations = components["equations"]
        inequalities = components["inequalities"]
        
        # Kiểm tra từ khóa
        keywords = {
            "system_of_equations": ["hệ phương trình", "hệ pt", "hpt", "nghiệm chung"],
            "quadratic": ["phương trình bậc 2", "bậc hai", "x^2", "ax^2"],
            "polynomial": ["đa thức", "bậc n", "phân tích đa thức"],
            "inequality": ["bất phương trình", "bất đẳng thức", "chứng minh"],
            "function": ["hàm số", "f(x)", "đồ thị", "biến thiên"],
            "root": ["giải phương trình", "tìm nghiệm", "nghiệm của"],
            "parametric": ["tham số", "m ∈", "với mọi m"],
            "absolute": ["giá trị tuyệt đối", "|x|", "trị tuyệt đối"],
            "rational": ["phân thức", "\\frac", "chia hết"]
        }
        
        for problem_type, keys in keywords.items():
            if any(key in text_lower for key in keys):
                return problem_type
        
        # Dựa vào cấu trúc
        if len(equations) >= 2:
            return "system_of_equations"
        elif len(inequalities) > 0:
            return "inequality_problem"
        elif any('^' in expr["raw"] for expr in components["expressions"]):
            return "polynomial"
        elif len(components["functions"]) > 0:
            return "function_analysis"
        
        return "general_algebra"
    
    def _analyze_expressions(self, expressions: List[Dict]) -> List[Dict]:
        """Phân tích chi tiết các biểu thức"""
        analyzed = []
        
        for expr in expressions:
            raw = expr["raw"]
            
            # Xác định bậc
            degree = self._determine_degree(raw)
            
            # Xác định loại
            expr_type = self._determine_expression_type(raw)
            
            # Tìm hệ số
            coefficients = self._extract_coefficients(raw)
            
            analyzed.append({
                "raw": raw,
                "simplified": expr.get("simplified", raw),
                "type": expr_type,
                "degree": degree,
                "coefficients": coefficients,
                "variables": expr.get("variables", set()),
                "is_solvable": self._is_potentially_solvable(raw)
            })
        
        return analyzed
    
    def _determine_degree(self, expr: str) -> int:
        """Xác định bậc của biểu thức"""
        # Tìm số mũ cao nhất
        exponents = re.findall(r'([a-zA-Z])\^?(\d*)', expr)
        
        max_degree = 0
        for var, exp in exponents:
            if exp:
                degree = int(exp)
            else:
                degree = 1 if var in expr else 0
            
            if degree > max_degree:
                max_degree = degree
        
        return max_degree
    
    def _determine_expression_type(self, expr: str) -> str:
        """Xác định loại biểu thức"""
        if '^' in expr or '**' in expr:
            return "polynomial"
        elif '/' in expr or '\\frac' in expr:
            return "rational"
        elif '√' in expr or 'sqrt' in expr:
            return "radical"
        elif '|' in expr:
            return "absolute"
        elif 'log' in expr or 'ln' in expr:
            return "logarithmic"
        elif 'sin' in expr or 'cos' in expr:
            return "trigonometric"
        else:
            return "linear"
    
    def _extract_coefficients(self, expr: str) -> Dict:
        """Trích xuất hệ số từ biểu thức"""
        # Mẫu: số + biến
        pattern = r'([+-]?\d*\.?\d*)([a-zA-Z])'
        matches = re.findall(pattern, expr)
        
        coefficients = {}
        for coeff, var in matches:
            if coeff in ['', '+']:
                coeff_value = 1
            elif coeff == '-':
                coeff_value = -1
            else:
                try:
                    coeff_value = float(coeff)
                except:
                    coeff_value = 1
            
            coefficients[var] = coeff_value
        
        return coefficients
    
    def _is_potentially_solvable(self, expr: str) -> bool:
        """Kiểm tra xem biểu thức có thể giải được không"""
        # Có dấu = và chứa biến
        if '=' in expr:
            lhs, rhs = expr.split('=', 1)
            has_var_lhs = any(c.isalpha() for c in lhs)
            has_var_rhs = any(c.isalpha() for c in rhs)
            return has_var_lhs or has_var_rhs
        
        return False
    
    def _build_dependency_graph(self, expressions: List[Dict]) -> Dict:
        """Xây dựng đồ thị phụ thuộc giữa các biểu thức"""
        graph = {
            "nodes": {},
            "edges": []
        }
        
        # Tạo node cho mỗi biểu thức
        for i, expr in enumerate(expressions):
            node_id = f"expr_{i}"
            graph["nodes"][node_id] = {
                "expression": expr["raw"],
                "type": expr["type"],
                "variables": list(expr["variables"]),
                "depends_on": []
            }
        
        # Tìm phụ thuộc (biểu thức chứa biến của nhau)
        for i, expr1 in enumerate(expressions):
            for j, expr2 in enumerate(expressions):
                if i != j:
                    vars1 = expr1["variables"]
                    vars2 = expr2["variables"]
                    
                    # Nếu có biến chung
                    common_vars = vars1.intersection(vars2)
                    if common_vars:
                        graph["edges"].append({
                            "from": f"expr_{i}",
                            "to": f"expr_{j}",
                            "common_variables": list(common_vars)
                        })
                        graph["nodes"][f"expr_{i}"]["depends_on"].append(f"expr_{j}")
        
        return graph
    
    def _infer_constraints(self, components: Dict, expressions: List[Dict]) -> List[Dict]:
        """Suy diễn các ràng buộc ẩn"""
        constraints = []
        
        # 1. Ràng buộc về kiểu số (nguyên, thực, dương)
        for expr in expressions:
            for var in expr["variables"]:
                # Nếu có trong bất phương trình
                for ineq in components["inequalities"]:
                    if var in ineq["lhs"] or var in ineq["rhs"]:
                        if '>' in ineq["operator"]:
                            constraints.append({
                                "variable": var,
                                "constraint": f"{var} > {ineq['rhs']}",
                                "type": "inequality"
                            })
        
        # 2. Ràng buộc từ điều kiện
        for condition in components["conditions"]:
            if "nguyên" in condition.lower():
                # Tìm biến trong điều kiện
                vars_in_cond = self._extract_vars_from_expr(condition)
                for var in vars_in_cond:
                    constraints.append({
                        "variable": var,
                        "constraint": f"{var} ∈ ℤ",
                        "type": "integer"
                    })
        
        # 3. Ràng buộc từ loại bài toán
        if components.get("functions"):
            constraints.append({
                "variable": "x",
                "constraint": "x ∈ ℝ",
                "type": "real",
                "reason": "Biến độc lập của hàm số thường là số thực"
            })
        
        return constraints
    
    def _suggest_solution_approach(self, problem_type: str, components: Dict) -> List[str]:
        """Đề xuất hướng giải dựa trên loại bài toán"""
        approaches = []
        
        strategy_map = {
            "system_of_equations": [
                "Sử dụng phương pháp thế hoặc cộng đại số",
                "Đưa về ma trận nếu hệ lớn",
                "Tìm nghiệm chung từ từng phương trình"
            ],
            "quadratic": [
                "Tính delta (Δ = b² - 4ac)",
                "Xét dấu của delta để biết số nghiệm",
                "Dùng công thức nghiệm: x = (-b ± √Δ)/2a"
            ],
            "inequality_problem": [
                "Chuyển vế, quy đồng",
                "Xét dấu biểu thức",
                "Lập bảng xét dấu",
                "Kiểm tra nghiệm biên"
            ],
            "function_analysis": [
                "Tìm tập xác định",
                "Tính đạo hàm f'(x)",
                "Lập bảng biến thiên",
                "Tìm cực trị nếu có"
            ],
            "polynomial": [
                "Phân tích đa thức thành nhân tử",
                "Sử dụng sơ đồ Horner nếu có nghiệm hữu tỉ",
                "Đặt ẩn phụ nếu là đa thức đối xứng"
            ],
            "parametric": [
                "Xét từng trường hợp của tham số",
                "Tìm điều kiện để phương trình có nghiệm",
                "Biện luận theo tham số"
            ]
        }
        
        return strategy_map.get(problem_type, [
            "Phân tích bài toán thành các bước nhỏ",
            "Rút gọn biểu thức nếu có thể",
            "Tìm điều kiện xác định",
            "Kiểm tra lại nghiệm với điều kiện ban đầu"
        ])

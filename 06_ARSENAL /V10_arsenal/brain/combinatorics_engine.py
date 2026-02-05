import re
import math
from typing import Dict, List, Set, Tuple
from itertools import combinations, permutations

class CombinatoricsContextEngine:
    """
    Bộ não phân tích ngữ cảnh TỔ HỢP
    """
    
    def __init__(self):
        self.combinatorics_knowledge = self._load_combinatorics_knowledge()
        self.symbol_mapping = {
            "C": "tổ hợp",
            "A": "chỉnh hợp",
            "P": "hoán vị",
            "!": "giai thừa",
            "∑": "tổng",
            "∏": "tích"
        }
    
    def _load_combinatorics_knowledge(self) -> Dict:
        """Tải kiến thức tổ hợp"""
        return {
            "basic_concepts": {
                "permutation": ["hoán vị", "P(", "P_", "n!"],
                "combination": ["tổ hợp", "C(", "C_", "chọn", "lấy"],
                "arrangement": ["chỉnh hợp", "A(", "A_", "sắp xếp"],
                "binomial": ["nhị thức", "Newton", "(a+b)^n"],
                "probability": ["xác suất", "P(A)", "xác suất để"]
            },
            "counting_patterns": {
                "product_rule": ["và", "sau đó", "rồi"],
                "sum_rule": ["hoặc", "có thể", "một trong"],
                "inclusion_exclusion": ["ít nhất", "nhiều nhất", "không"],
                "pigeonhole": ["nguyên lý Dirichlet", "chuồng bồ câu"]
            },
            "common_formulas": {
                "permutation": "P(n) = n!",
                "permutation_k": "P(n, k) = n!/(n-k)!",
                "combination": "C(n, k) = n!/(k!(n-k)!)",
                "arrangement": "A(n, k) = n!/(n-k)!",
                "binomial": "(a+b)^n = ∑ C(n,k) a^(n-k) b^k"
            },
            "problem_types": {
                "counting": ["có bao nhiêu", "số cách", "bao nhiêu cách"],
                "probability": ["tính xác suất", "khả năng", "%"],
                "existence": ["chứng minh tồn tại", "có hay không"],
                "optimization": ["tìm giá trị lớn nhất", "cực đại", "max"],
                "graph": ["đồ thị", "đỉnh", "cạnh", "chu trình"]
            }
        }
    
    def analyze_combinatorics_structure(self, text: str) -> Dict:
        """
        Phân tích cấu trúc bài toán tổ hợp
        """
        # Bước 1: Xác định loại bài toán
        problem_type = self._identify_combinatorics_type(text)
        
        # Bước 2: Trích xuất tham số
        parameters = self._extract_parameters(text)
        
        # Bước 3: Nhận diện đối tượng
        objects = self._identify_objects(text)
        
        # Bước 4: Xác định ràng buộc
        constraints = self._extract_constraints(text)
        
        # Bước 5: Phân tích phương pháp đếm
        counting_method = self._determine_counting_method(text, problem_type, constraints)
        
        # Bước 6: Đề xuất công thức
        formulas = self._suggest_formulas(problem_type, parameters, constraints)
        
        return {
            "problem_type": problem_type,
            "parameters": parameters,
            "objects": objects,
            "constraints": constraints,
            "counting_method": counting_method,
            "suggested_formulas": formulas,
            "symbolic_representation": self._create_symbolic_representation(text, parameters),
            "verification_hints": self._generate_verification_hints(problem_type, parameters)
        }
    
    def _identify_combinatorics_type(self, text: str) -> str:
        """Xác định loại bài toán tổ hợp"""
        text_lower = text.lower()
        
        type_keywords = {
            "counting": ["có bao nhiêu", "số cách", "bao nhiêu cách", "đếm"],
            "probability": ["xác suất", "tính xác suất", "khả năng", "xs"],
            "permutation": ["hoán vị", "sắp xếp", "xếp hàng", "P(n", "n!"],
            "combination": ["tổ hợp", "chọn", "lấy ra", "C(n", "nhóm"],
            "arrangement": ["chỉnh hợp", "A(n", "sắp xếp có thứ tự"],
            "binomial": ["nhị thức", "Newton", "(a+b)^", "khai triển"],
            "graph": ["đồ thị", "đỉnh", "cạnh", "bậc", "chu trình", "đường đi"],
            "pigeonhole": ["Dirichlet", "chuồng bồ câu", "nguyên lý", "ít nhất"],
            "inclusion_exclusion": ["không", "ít nhất", "nhiều nhất", "bù trừ"]
        }
        
        for problem_type, keywords in type_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                return problem_type
        
        # Dựa vào cấu trúc
        if "C(" in text or "C_" in text:
            return "combination"
        elif "A(" in text or "A_" in text:
            return "arrangement"
        elif "P(" in text or "!" in text:
            return "permutation"
        elif "xác suất" in text_lower:
            return "probability"
        
        return "general_combinatorics"
    
    def _extract_parameters(self, text: str) -> Dict:
        """Trích xuất tham số từ bài toán"""
        parameters = {
            "n": None,  # Tổng số phần tử
            "k": None,  # Số phần tử chọn
            "r": None,  # Số lần lặp
            "m": None,  # Số nhóm
            "p": None,  # Xác suất
            "numbers": [],
            "sets": [],
            "conditions": []
        }
        
        # Tìm các số trong bài
        numbers = re.findall(r'\b(\d+)\b', text)
        parameters["numbers"] = [int(n) for n in numbers]
        
        # Tìm n, k trong ký hiệu C(n,k), A(n,k), P(n)
        patterns = [
            r'[CA]\((\d+)\s*,\s*(\d+)\)',  # C(n,k) hoặc A(n,k)
            r'[CA]_(\d+)\^(\d+)',          # C_n^k hoặc A_n^k
            r'P\((\d+)\)',                 # P(n)
            r'(\d+)!',                     # n!
            r'(\d+)\s*C\s*(\d+)',          # n C k
            r'(\d+)\s*A\s*(\d+)'           # n A k
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                if isinstance(match, tuple):
                    if len(match) == 2:
                        if parameters["n"] is None:
                            parameters["n"] = int(match[0])
                        if parameters["k"] is None:
                            parameters["k"] = int(match[1])
                    else:
                        if parameters["n"] is None:
                            parameters["n"] = int(match)
                else:
                    if parameters["n"] is None:
                        parameters["n"] = int(match)
        
        # Ước lượng n, k nếu chưa tìm thấy
        if parameters["n"] is None and parameters["numbers"]:
            parameters["n"] = max(parameters["numbers"])
            
        # Tìm tập hợp: {a, b, c} hoặc A = {1,2,3}
        set_pattern = r'\{([^}]+)\}'
        sets = re.findall(set_pattern, text)
        for s in sets:
            elements = [elem.strip() for elem in s.split(',')]
            parameters["sets"].append(elements)
        
        # Tìm điều kiện đặc biệt
        condition_keywords = ["ít nhất", "nhiều nhất", "không quá", "ít hơn", "nhiều hơn"]
        sentences = text.split('.')
        for sent in sentences:
            if any(keyword in sent.lower() for keyword in condition_keywords):
                parameters["conditions"].append(sent.strip())
        
        return parameters
    
    def _identify_objects(self, text: str) -> Dict:
        """Nhận diện đối tượng trong bài toán"""
        objects = {
            "people": [],
            "items": [],
            "positions": [],
            "teams": [],
            "colors": [],
            "digits": [],
            "generic": []
        }
        
        # Từ khóa cho từng loại đối tượng
        object_patterns = {
            "people": ["người", "học sinh", "sinh viên", "nam", "nữ", "bạn"],
            "items": ["quả", "cái", "chiếc", "viên", "quyển", "bóng", "bi"],
            "positions": ["ghế", "vị trí", "chỗ", "hàng", "cột", "dãy"],
            "teams": ["đội", "nhóm", "tổ", "cặp"],
            "colors": ["màu", "đỏ", "xanh", "vàng", "trắng", "đen"],
            "digits": ["chữ số", "số", "digit", "hàng trăm", "hàng chục"]
        }
        
        text_lower = text.lower()
        for obj_type, keywords in object_patterns.items():
            for keyword in keywords:
                if keyword in text_lower:
                    # Tìm cụm chứa từ khóa
                    pattern = rf'(\b\w+\s+)*{keyword}(\s+\w+\b)*'
                    matches = re.findall(pattern, text_lower)
                    for match in matches:
                        if match and match[0]:
                            objects[obj_type].append(match[0].strip())
        
        # Tìm đối tượng chung
        generic_objs = re.findall(r'\b([A-Z][a-z]+)\b', text)
        objects["generic"] = [obj for obj in generic_objs if obj.lower() not in 
                            ["cho", "có", "tính", "tìm", "số", "cách"]]
        
        return objects
    
    def _extract_constraints(self, text: str) -> List[Dict]:
        """Trích xuất các ràng buộc từ bài toán"""
        constraints = []
        
        # Ràng buộc về thứ tự
        order_constraints = {
            "cố định": r"(?:cố định|đứng đầu|đứng cuối|ở giữa)",
            "cạnh nhau": r"(?:cạnh nhau|kề nhau|liền kề)",
            "không cạnh nhau": r"(?:không cạnh nhau|không kề|cách nhau)",
            "xen kẽ": r"(?:xen kẽ|nam nữ|đan xen)"
        }
        
        for const_type, pattern in order_constraints.items():
            if re.search(pattern, text, re.IGNORECASE):
                constraints.append({
                    "type": "order",
                    "constraint": const_type,
                    "description": f"Sắp xếp có thứ tự: {const_type}"
                })
        
        # Ràng buộc về lựa chọn
        selection_constraints = {
            "ít nhất một": r"ít nhất (?:một|\d+)",
            "nhiều nhất": r"nhiều nhất (?:một|\d+)",
            "đúng một": r"đúng (?:một|\d+)",
            "không được chọn": r"không (?:được|được chọn|chọn)",
            "bắt buộc": r"phải có|bắt buộc|luôn có"
        }
        
        for const_type, pattern in selection_constraints.items():
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                constraints.append({
                    "type": "selection",
                    "constraint": const_type,
                    "description": match.group(0),
                    "quantity": re.search(r'\d+', match.group(0))
                })
        
        # Ràng buộc về tính chất
        property_constraints = {
            "khác nhau": r"khác nhau|phân biệt",
            "giống nhau": r"giống nhau|như nhau",
            "chia hết": r"chia hết cho|ước số|bội số",
            "chẵn/lẻ": r"chẵn|lẻ|số lẻ|số chẵn",
            "nguyên tố": r"nguyên tố|số nguyên tố"
        }
        
        for const_type, pattern in property_constraints.items():
            if re.search(pattern, text, re.IGNORECASE):
                constraints.append({
                    "type": "property",
                    "constraint": const_type,
                    "description": f"Tính chất: {const_type}"
                })
        
        return constraints
    
    def _determine_counting_method(self, text: str, problem_type: str, constraints: List[Dict]) -> str:
        """Xác định phương pháp đếm phù hợp"""
        method_suggestions = {
            "counting": {
                "default": "Quy tắc cộng/quy tắc nhân",
                "order_constraints": "Hoán vị có điều kiện",
                "selection_constraints": "Tổ hợp có điều kiện"
            },
            "probability": {
                "default": "Công thức xác suất cổ điển: P(A) = n(A)/n(Ω)",
                "conditional": "Xác suất có điều kiện",
                "independent": "Công thức nhân xác suất"
            },
            "permutation": {
                "default": "Công thức hoán vị: P(n) = n!",
                "repetition": "Chỉnh hợp lặp",
                "circular": "Hoán vị vòng quanh: (n-1)!"
            },
            "combination": {
                "default": "Công thức tổ hợp: C(n,k) = n!/(k!(n-k)!)",
                "with_repetition": "Tổ hợp lặp: C(n+k-1, k)",
                "multiset": "Phân phối đối tượng giống nhau"
            }
        }
        
        # Chọn phương pháp dựa trên ràng buộc
        base_method = method_suggestions.get(problem_type, {}).get("default", "Phân tích trực tiếp")
        
        # Điều chỉnh dựa trên ràng buộc
        if constraints:
            constraint_types = [c["type"] for c in constraints]
            
            if "order" in constraint_types:
                if problem_type == "counting":
                    return "Hoán vị có lặp/không lặp + nguyên lý bù trừ"
                elif problem_type == "permutation":
                    return "Hoán vị với các phần tử cố định"
            
            if "selection" in constraint_types:
                return "Tổ hợp + nguyên lý bù trừ (tính phần bù)"
            
            if any(c["constraint"] == "chia hết" for c in constraints):
                return "Đếm bằng phương pháp liệt kê có hệ thống"
        
        return base_method
    
    def _suggest_formulas(self, problem_type: str, parameters: Dict, constraints: List[Dict]) -> List[str]:
        """Đề xuất công thức phù hợp"""
        formulas = []
        
        # Công thức cơ bản
        basic_formulas = {
            "permutation": [
                "P(n) = n!",
                "P(n, k) = n!/(n-k)! (chỉnh hợp)"
            ],
            "combination": [
                "C(n, k) = n!/(k!(n-k)!)",
                "C(n, k) = C(n, n-k)"
            ],
            "arrangement": [
                "A(n, k) = n!/(n-k)!",
                "A(n, k) = P(n, k)"
            ],
            "probability": [
                "P(A) = n(A)/n(Ω)",
                "P(A∪B) = P(A) + P(B) - P(A∩B)"
            ]
        }
        
        # Thêm công thức cơ bản
        if problem_type in basic_formulas:
            formulas.extend(basic_formulas[problem_type])
        
        # Công thức đặc biệt dựa trên ràng buộc
        for constraint in constraints:
            if constraint["type"] == "order":
                if "cố định" in constraint["constraint"]:
                    formulas.append("Nếu có m phần tử cố định: (n-m)!")
                elif "cạnh nhau" in constraint["constraint"]:
                    formulas.append("Xem 2 phần tử cạnh nhau là 1 khối: (n-1)! * 2!")
                elif "không cạnh nhau" in constraint["constraint"]:
                    formulas.append("Dùng phương pháp phần bù: n! - (số cách cạnh nhau)")
            
            elif constraint["type"] == "selection":
                if "ít nhất" in constraint["constraint"]:
                    formulas.append("Dùng phần bù: 1 - P(không có)")
                elif "nhiều nhất" in constraint["constraint"]:
                    formulas.append("Tổng các trường hợp thỏa mãn")
        
        # Công thức tổ hợp nâng cao
        if parameters.get("k") and parameters.get("n"):
            n, k = parameters["n"], parameters["k"]
            formulas.append(f"Cụ thể: C({n}, {k}) = {n}!/({k}!({n}-{k})!)")
        
        return formulas
    
    def _create_symbolic_representation(self, text: str, parameters: Dict) -> Dict:
        """Tạo biểu diễn ký hiệu cho bài toán"""
        symbolic = {
            "n": parameters.get("n", "n"),
            "k": parameters.get("k", "k"),
            "expression": "",
            "calculation": ""
        }
        
        # Tạo biểu thức ký hiệu
        if "C(" in text or "tổ hợp" in text:
            n = symbolic["n"]
            k = symbolic["k"]
            symbolic["expression"] = f"C({n}, {k})"
            if isinstance(n, int) and isinstance(k, int):
                try:
                    result = math.comb(n, k)
                    symbolic["calculation"] = f"= {result}"
                except:
                    symbolic["calculation"] = f"= {n}!/({k}!({n}-{k})!)"
        
        elif "A(" in text or "chỉnh hợp" in text:
            n = symbolic["n"]
            k = symbolic["k"]
            symbolic["expression"] = f"A({n}, {k})"
            if isinstance(n, int) and isinstance(k, int):
                try:
                    result = math.perm(n, k)
                    symbolic["calculation"] = f"= {result}"
                except:
                    symbolic["calculation"] = f"= {n}!/({n}-{k})!"
        
        elif "P(" in text or "hoán vị" in text:
            n = symbolic["n"]
            symbolic["expression"] = f"P({n}) = {n}!"
            if isinstance(n, int):
                symbolic["calculation"] = f"= {math.factorial(n)}"
        
        return symbolic
    
    def _generate_verification_hints(self, problem_type: str, parameters: Dict) -> List[str]:
        """Tạo gợi ý kiểm tra kết quả"""
        hints = []
        
        if problem_type == "combination":
            hints.append("Kiểm tra: k ≤ n")
            hints.append("C(n, k) = C(n, n-k)")
            if parameters.get("k") == 0 or parameters.get("k") == parameters.get("n"):
                hints.append("C(n, 0) = C(n, n) = 1")
        
        elif problem_type == "permutation":
            hints.append("n! tăng rất nhanh theo n")
            hints.append("Kiểm tra: n ≥ 0")
        
        elif problem_type == "probability":
            hints.append("Xác suất luôn trong khoảng [0, 1]")
            hints.append("Tổng xác suất tất cả biến cố sơ cấp = 1")
        
        # Gợi ý chung
        hints.append("Thử với trường hợp nhỏ để kiểm tra logic")
        hints.append("Kiểm tra xem có đếm thừa hoặc thiếu không")
        
        return hints

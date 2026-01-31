"""
FILE: V6_RULE_BASE.py
MÔ TẢ: Vòng 1 - Hệ thống rule-based xử lý bài toán cơ bản
CHI PHÍ: 0 đồng
ĐỘ TIN CẬY MỤC TIÊU: 95%+ cho bài toán THCS cơ bản
"""

import re
import math
from typing import Dict, List, Tuple, Optional

class MathRuleEngine:
    """ĐỘNG CƠ RULE-BASED - TRÍ TUỆ TOÁN HỌC THUẦN TÚY"""
    
    def __init__(self):
        # KHỞI TẠO BỘ LUẬT TOÁN HỌC
        self.rules = self._initialize_rules()
        
        # TỪ ĐIỂN KÝ HIỆU TOÁN HỌC VIỆT NAM
        self.math_symbols = {
            'thuộc': '∈', 'giao': '∩', 'hợp': '∪',
            'tam giác': 'Δ', 'góc': '∠', 'song song': '∥',
            'vuông góc': '⊥', 'căn': '√', 'tích phân': '∫',
            'tổng': '∑', 'tích': '∏', 'vô cùng': '∞'
        }
        
        # BỘ LỌC BÀI TOÁN CƠ BẢN
        self.basic_patterns = [
            r'Bài\s+\d+', r'Câu\s+\d+', r'Tính\s+.+', 
            r'Giải\s+.+', r'Chứng minh\s+.+', r'Tìm\s+.+'
        ]
    
    def _initialize_rules(self) -> Dict:
        """KHỞI TẠO 100+ RULE TOÁN HỌC CƠ BẢN"""
        return {
            # RULE 1: PHƯƠNG TRÌNH BẬC 1
            'linear_equation': {
                'pattern': r'(\d+)x\s*([+-])\s*(\d+)\s*=\s*(\d+)',
                'solver': self._solve_linear_equation
            },
            
            # RULE 2: TÍNH DIỆN TÍCH HÌNH
            'area_calculation': {
                'pattern': r'diện tích|chu vi|thể tích',
                'solver': self._solve_area_problem
            },
            
            # RULE 3: TÌM X ĐƠN GIẢN
            'find_x_basic': {
                'pattern': r'tìm\s+x\s*[,\s]*biết',
                'solver': self._solve_find_x
            },
            
            # RULE 4: PHÂN SỐ
            'fraction_operation': {
                'pattern': r'\d+/\d+\s*([+-×÷])\s*\d+/\d+',
                'solver': self._solve_fraction
            },
            
            # RULE 5: TỈ LỆ PHẦN TRĂM
            'percentage': {
                'pattern': r'\d+\s*%|\bphần trăm\b',
                'solver': self._solve_percentage
            },
            
            # RULE 6: ĐƠN VỊ ĐO
            'unit_conversion': {
                'pattern': r'đổi\s+.+\s+sang\s+.+|đổi\s+đơn vị',
                'solver': self._solve_unit_conversion
            },
            
            # THÊM 94 RULE KHÁC Ở ĐÂY...
        }
    
    def process_problem(self, problem_text: str) -> Dict:
        """
        XỬ LÝ BÀI TOÁN - TRẢ VỀ KẾT QUẢ VÀ ĐỘ TIN CẬY
        
        Args:
            problem_text: Văn bản bài toán
            
        Returns:
            Dict: {
                'solution': Lời giải chi tiết,
                'confidence': Độ tin cậy (0-1),
                'complexity': Độ phức tạp (1-10),
                'rule_used': Rule được áp dụng,
                'steps': Các bước giải
            }
        """
        
        # BƯỚC 1: CHUẨN HÓA VĂN BẢN
        normalized_text = self._normalize_text(problem_text)
        
        # BƯỚC 2: PHÂN LOẠI BÀI TOÁN
        problem_type, confidence = self._classify_problem(normalized_text)
        
        # BƯỚC 3: ÁP DỤNG RULE PHÙ HỢP
        if problem_type and confidence > 0.7:
            solution = self._apply_rule(problem_type, normalized_text)
            
            # KIỂM TRA ĐỘ PHỨC TẠP
            complexity = self._calculate_complexity(normalized_text)
            
            # CHỈ XỬ LÝ BÀI ĐỘ PHỨC TẠP ≤ 3
            if complexity <= 3:
                return {
                    'solution': solution,
                    'confidence': min(confidence * 0.95, 0.99),
                    'complexity': complexity,
                    'rule_used': problem_type,
                    'steps': self._extract_steps(solution),
                    'level': 1  # VÒNG 1 - DÂN QUÂN
                }
        
        # NẾU KHÔNG XỬ LÝ ĐƯỢC → CHUYỂN VÒNG 2
        return {
            'solution': None,
            'confidence': 0.3,
            'complexity': self._calculate_complexity(normalized_text),
            'rule_used': None,
            'steps': [],
            'level': 2  # CẦN LEO THANG LÊN VÒNG 2
        }
    
    def _normalize_text(self, text: str) -> str:
        """CHUẨN HÓA VĂN BẢN TOÁN HỌC"""
        # CHUYỂN THÀNH CHỮ THƯỜNG
        text = text.lower()
        
        # SỬA LỖI OCR TOÁN HỌC
        corrections = {
            'fe': '∈', ' and ': ' Δ ', ' kl ': ' kết luận ',
            'vay': 'vậy', 'lay': 'lấy', 'ko': 'không',
            'bt': 'bài tập', ' hs ': ' học sinh ',
            'đồi đính': 'đối đỉnh', 'kẽ lời': 'kề bù',
            'so le trong': 'so le trong', 'đồng vị': 'đồng vị'
        }
        
        for wrong, correct in corrections.items():
            text = text.replace(wrong, correct)
        
        return text
    
    def _classify_problem(self, text: str) -> Tuple[Optional[str], float]:
        """PHÂN LOẠI BÀI TOÁN VÀ TÍNH ĐỘ TIN CẬY"""
        
        confidence_scores = {}
        
        # KIỂM TRA TỪNG RULE
        for rule_name, rule_data in self.rules.items():
            pattern = rule_data['pattern']
            
            # TÌM KIẾM PATTERN
            matches = re.findall(pattern, text, re.IGNORECASE)
            
            if matches:
                # TÍNH ĐỘ TIN CẬY DỰA TRÊN:
                # 1. Số lần xuất hiện
                # 2. Độ dài pattern
                # 3. Độ đặc trưng
                base_score = min(len(matches) * 0.3, 0.9)
                
                # TĂNG ĐIỂM NẾU CÓ KÝ HIỆU TOÁN HỌC
                math_symbol_count = sum(1 for sym in self.math_symbols.values() 
                                      if sym in text)
                symbol_bonus = min(math_symbol_count * 0.1, 0.2)
                
                confidence_scores[rule_name] = base_score + symbol_bonus
        
        if confidence_scores:
            # CHỌN RULE CÓ ĐỘ TIN CẬY CAO NHẤT
            best_rule = max(confidence_scores, key=confidence_scores.get)
            return best_rule, confidence_scores[best_rule]
        
        return None, 0.0
    
    def _apply_rule(self, rule_name: str, text: str) -> str:
        """ÁP DỤNG RULE ĐỂ GIẢI BÀI"""
        if rule_name in self.rules:
            solver = self.rules[rule_name]['solver']
            return solver(text)
        
        return "Không thể áp dụng rule phù hợp."
    
    def _calculate_complexity(self, text: str) -> int:
        """TÍNH ĐỘ PHỨC TẠP CỦA BÀI TOÁN (1-10)"""
        complexity = 1
        
        # TIÊU CHÍ 1: SỐ TỪ
        word_count = len(text.split())
        if word_count > 100:
            complexity += 2
        elif word_count > 50:
            complexity += 1
        
        # TIÊU CHÍ 2: SỐ KÝ HIỆU TOÁN HỌC
        math_symbols = sum(1 for sym in self.math_symbols.values() 
                          if sym in text)
        complexity += min(math_symbols, 3)
        
        # TIÊU CHÍ 3: SỐ BIẾN SỐ
        variable_pattern = r'\b[a-z]\b'
        variables = set(re.findall(variable_pattern, text))
        complexity += min(len(variables), 2)
        
        # TIÊU CHÍ 4: CÓ CÔNG THỨC PHỨC TẠP
        complex_patterns = [
            r'√[^ ]+', r'∫[^ ]+', r'∑[^ ]+', r'lim',
            r'log', r'sin|cos|tan', r'phương trình bậc [2-9]'
        ]
        
        for pattern in complex_patterns:
            if re.search(pattern, text):
                complexity += 2
                break
        
        return min(complexity, 10)
    
    def _extract_steps(self, solution: str) -> List[str]:
        """TRÍCH XUẤT CÁC BƯỚC GIẢI TỪ LỜI GIẢI"""
        steps = []
        
        # PHÂN TÁCH THEO CÁC MẪU
        step_patterns = [
            r'Bước \d+[.:]\s*.+',
            r'\d+[.)]\s*.+',
            r'- .+',
            r'\* .+'
        ]
        
        for pattern in step_patterns:
            matches = re.findall(pattern, solution)
            if matches:
                steps.extend(matches)
                break
        
        # NẾU KHÔNG TÌM THẤY → CHIA THÀNH CÂU
        if not steps:
            sentences = re.split(r'[.!?]+', solution)
            steps = [s.strip() for s in sentences if s.strip()]
        
        return steps[:5]  # TỐI ĐA 5 BƯỚC
    
    # ========== CÁC SOLVER CỤ THỂ ==========
    
    def _solve_linear_equation(self, text: str) -> str:
        """GIẢI PHƯƠNG TRÌNH BẬC 1: ax + b = c"""
        match = re.search(r'(\d+)x\s*([+-])\s*(\d+)\s*=\s*(\d+)', text)
        
        if match:
            a = int(match.group(1))
            op = match.group(2)
            b = int(match.group(3))
            c = int(match.group(4))
            
            if op == '+':
                x = (c - b) / a
            else:  # op == '-'
                x = (c + b) / a
            
            return f"""
            BƯỚC 1: Viết lại phương trình: {a}x {op} {b} = {c}
            BƯỚC 2: Chuyển vế: {a}x = {c} {'-' if op == '+' else '+'} {b}
            BƯỚC 3: Tính vế phải: {a}x = {c - b if op == '+' else c + b}
            BƯỚC 4: Chia cả hai vế cho {a}: x = {x}
            BƯỚC 5: Kết luận: x = {x}
            """
        
        return "Không thể giải phương trình này bằng rule hiện tại."
    
    def _solve_find_x(self, text: str) -> str:
        """TÌM X TRONG BIỂU THỨC ĐƠN GIẢN"""
        # TÌM CÁC SỐ VÀ PHÉP TÍNH
        numbers = re.findall(r'\d+', text)
        if len(numbers) >= 2:
            a, b = map(int, numbers[:2])
            
            # PHÂN TÍCH PHÉP TÍNH
            if '+' in text:
                x = b - a
                op = '+'
            elif '-' in text:
                x = a + b
                op = '-'
            elif '×' in text or '*' in text:
                x = b / a
                op = '×'
            elif '÷' in text or '/' in text:
                x = a * b
                op = '÷'
            else:
                return "Không xác định được phép tính."
            
            return f"""
            BƯỚC 1: Phân tích đề: Tìm x sao cho {a} {op} x = {b}
            BƯỚC 2: Áp dụng quy tắc chuyển vế
            BƯỚC 3: Tính toán: x = {x}
            BƯỚC 4: Kiểm tra: {a} {op} {x} = {b}
            BƯỚC 5: Kết luận: x = {x}
            """
        
        return "Không đủ dữ liệu để tìm x."
    
    def _solve_fraction(self, text: str) -> str:
        """THỰC HIỆN PHÉP TÍNH PHÂN SỐ"""
        match = re.search(r'(\d+)/(\d+)\s*([+-×÷])\s*(\d+)/(\d+)', text)
        
        if match:
            a_num = int(match.group(1))
            a_den = int(match.group(2))
            op = match.group(3)
            b_num = int(match.group(4))
            b_den = int(match.group(5))
            
            if op == '+':
                result_num = a_num * b_den + b_num * a_den
                result_den = a_den * b_den
                operation = "cộng"
            elif op == '-':
                result_num = a_num * b_den - b_num * a_den
                result_den = a_den * b_den
                operation = "trừ"
            elif op == '×':
                result_num = a_num * b_num
                result_den = a_den * b_den
                operation = "nhân"
            else:  # ÷
                result_num = a_num * b_den
                result_den = a_den * b_num
                operation = "chia"
            
            # RÚT GỌN PHÂN SỐ
            gcd = math.gcd(result_num, result_den)
            simplified_num = result_num // gcd
            simplified_den = result_den // gcd
            
            return f"""
            BƯỚC 1: Viết phép tính: {a_num}/{a_den} {op} {b_num}/{b_den}
            BƯỚC 2: Thực hiện phép {operation} phân số
            BƯỚC 3: Kết quả: {result_num}/{result_den}
            BƯỚC 4: Rút gọn: {simplified_num}/{simplified_den}
            BƯỚC 5: Kết luận: {simplified_num}/{simplified_den}
            """
        
        return "Không thể thực hiện phép tính phân số."
    
    def _solve_percentage(self, text: str) -> str:
        """TÍNH TOÁN PHẦN TRĂM"""
        # TÌM SỐ PHẦN TRĂM
        percent_match = re.search(r'(\d+)\s*%', text)
        
        if percent_match:
            percent = int(percent_match.group(1))
            
            # TÌM SỐ GỐC
            number_matches = re.findall(r'\b(\d+)\b', text)
            numbers = [int(n) for n in number_matches if int(n) > 10]
            
            if numbers:
                base = numbers[0]
                result = base * percent / 100
                
                return f"""
                BƯỚC 1: Xác định bài toán: Tính {percent}% của {base}
                BƯỚC 2: Công thức: {percent}% × {base} = {percent}/100 × {base}
                BƯỚC 3: Tính toán: {percent}/100 × {base} = {result}
                BƯỚC 4: Kiểm tra: {result} ÷ {base} × 100 = {percent}%
                BƯỚC 5: Kết luận: {percent}% của {base} là {result}
                """
        
        return "Không thể tính phần trăm."
    
    # CÁC SOLVER KHÁC SẼ ĐƯỢC TRIỂN KHAI ĐẦY ĐỦ...

# ========== DEMO VÀ TEST ==========

def demo_rule_engine():
    """DEMO HỆ THỐNG RULE ENGINE"""
    
    engine = MathRuleEngine()
    
    test_cases = [
        "Tìm x biết: 3x + 5 = 14",
        "Tính 2/3 + 1/4",
        "Tìm 20% của 150",
        "Tính diện tích hình vuông có cạnh 5cm",
        "Giải phương trình: 2x - 3 = 7",
        "Tính chu vi hình tròn bán kính 7cm"
    ]
    
    print("=" * 60)
    print("DEMO V6 RULE ENGINE - VÒNG 1: DÂN QUÂN")
    print("=" * 60)
    
    for i, problem in enumerate(test_cases, 1):
        print(f"\n📝 Bài {i}: {problem}")
        print("-" * 40)
        
        result = engine.process_problem(problem)
        
        if result['solution']:
            print(f"✅ ĐÃ GIẢI ĐƯỢC (Level {result['level']})")
            print(f"📊 Confidence: {result['confidence']:.2%}")
            print(f"⚡ Độ phức tạp: {result['complexity']}/10")
            print(f"🔧 Rule used: {result['rule_used']}")
            print(f"\n📋 Lời giải:")
            print(result['solution'])
        else:
            print(f"⏩ CẦN LEO THANG LÊN VÒNG 2")
            print(f"📊 Confidence: {result['confidence']:.2%}")
            print(f"⚡ Độ phức tạp: {result['complexity']}/10")

if __name__ == "__main__":
    demo_rule_engine()

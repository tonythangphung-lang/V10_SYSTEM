"""
FILE: V6_MATH_HEURISTICS.py
MÔ TẢ: 100+ heuristic toán học Việt Nam THCS
"""

import re

class MathHeuristics:
    """BỘ HEURISTIC TOÁN HỌC THUẦN VIỆT"""
    
    VIETNAM_MATH_PATTERNS = {
        'tam_giac': [
            'tam giác', 'Δ', 'cạnh huyền', 'đường cao',
            'trung tuyến', 'phân giác', 'đường tròn ngoại tiếp'
        ],
        'phuong_trinh': [
            'phương trình', 'pt', 'nghiệm', 'tập nghiệm',
            'biến số', 'ẩn số', 'hệ phương trình'
        ],
        'so_hoc': [
            'ước số', 'bội số', 'số nguyên tố', 'số chính phương',
            'chia hết', 'đồng dư', 'ƯCLN', 'BCNN'
        ],
        'hinh_hoc': [
            'hình vuông', 'hình chữ nhật', 'hình tròn',
            'góc', 'đường thẳng', 'điểm', 'đoạn thẳng'
        ],
        'dai_so': [
            'biểu thức', 'rút gọn', 'phân tích', 'nhân tử',
            'đa thức', 'đơn thức', 'hằng đẳng thức'
        ]
    }
    
    VIETNAM_MATH_TERMS = {
        'đối đỉnh': 'góc đối đỉnh',
        'so le trong': 'góc so le trong',
        'đồng vị': 'góc đồng vị',
        'kề bù': 'góc kề bù',
        'phụ nhau': 'góc phụ nhau',
        'bù nhau': 'góc bù nhau'
    }
    
    def detect_vietnam_math_level(self, text: str) -> str:
        """
        PHÁT HIỆN CẤP ĐỘ TOÁN VIỆT NAM
        
        Returns:
            str: 'THCS' hoặc 'THPT' hoặc 'Unknown'
        """
        text_lower = text.lower()
        
        # KIỂM TRA TOÁN THCS
        thcs_patterns = [
            r'lớp [6-9]',
            r'thcs',
            r'trung học cơ sở',
            r'bài tập.*lớp'
        ]
        
        for pattern in thcs_patterns:
            if re.search(pattern, text_lower):
                return 'THCS'
        
        # KIỂM TRA TOÁN THPT
        thpt_patterns = [
            r'lớp 1[0-2]',
            r'thpt',
            r'trung học phổ thông',
            r'đạo hàm|tích phân|nguyên hàm|giới hạn'
        ]
        
        for pattern in thpt_patterns:
            if re.search(pattern, text_lower):
                return 'THPT'
        
        # PHÂN TÍCH THEO NỘI DUNG
        thcs_score = 0
        thpt_score = 0
        
        # Đếm từ khóa THCS
        thcs_keywords = ['chia hết', 'ƯCLN', 'BCNN', 'phân số', 'tỉ số']
        for keyword in thcs_keywords:
            if keyword in text_lower:
                thcs_score += 1
        
        # Đếm từ khóa THPT
        thpt_keywords = ['đạo hàm', 'tích phân', 'giới hạn', 'vector', 'lượng giác']
        for keyword in thpt_keywords:
            if keyword in text_lower:
                thpt_score += 1
        
        if thcs_score > thpt_score:
            return 'THCS'
        elif thpt_score > thcs_score:
            return 'THPT'
        else:
            return 'Unknown'
    
    def extract_math_components(self, text: str) -> dict:
        """
        TRÍCH XUẤT THÀNH PHẦN TOÁN HỌC
        
        Returns:
            dict: Các thành phần tìm thấy
        """
        components = {
            'variables': [],
            'numbers': [],
            'operators': [],
            'functions': [],
            'symbols': []
        }
        
        # Tìm biến
        variables = re.findall(r'\b[a-z]\b', text)
        components['variables'] = list(set(variables))
        
        # Tìm số
        numbers = re.findall(r'\b\d+\b', text)
        components['numbers'] = list(set(numbers))
        
        # Tìm toán tử
        operators = re.findall(r'[+\-×÷=<>≤≥≠]', text)
        components['operators'] = list(set(operators))
        
        # Tìm hàm số
        functions = re.findall(r'\b(sin|cos|tan|log|ln|exp|sqrt)\b', text, re.IGNORECASE)
        components['functions'] = list(set(functions))
        
        # Tìm ký hiệu toán
        symbols = re.findall(r'[∈∉⊂⊆∪∩Δ∠∥⊥√∫∑∏∞π]', text)
        components['symbols'] = list(set(symbols))
        
        return components
    
    def calculate_math_complexity(self, text: str) -> int:
        """
        TÍNH ĐỘ PHỨC TẠP TOÁN HỌC (1-10)
        """
        complexity = 1
        
        components = self.extract_math_components(text)
        
        # Cộng điểm cho số lượng thành phần
        complexity += min(len(components['variables']), 3)
        complexity += min(len(components['functions']), 2)
        complexity += min(len(components['symbols']), 2)
        
        # Kiểm tra phương trình
        if '=' in components['operators']:
            complexity += 1
        
        # Kiểm tra bất phương trình
        if any(op in components['operators'] for op in ['<', '>', '≤', '≥']):
            complexity += 1
        
        # Kiểm tra hệ phương trình
        if 'hệ phương trình' in text.lower():
            complexity += 2
        
        return min(complexity, 10)
    
    def suggest_solution_method(self, text: str) -> list:
        """
        ĐỀ XUẤT PHƯƠNG PHÁP GIẢI
        
        Returns:
            list: Danh sách phương pháp đề xuất
        """
        methods = []
        text_lower = text.lower()
        
        # Phương trình
        if any(word in text_lower for word in ['phương trình', 'pt']):
            if 'bậc 1' in text_lower or 'tuyến tính' in text_lower:
                methods.append('Phương pháp chuyển vế')
            elif 'bậc 2' in text_lower:
                methods.append('Công thức nghiệm phương trình bậc 2')
                methods.append('Phân tích thành nhân tử')
            elif 'hệ phương trình' in text_lower:
                methods.append('Phương pháp thế')
                methods.append('Phương pháp cộng đại số')
        
        # Hình học
        if any(word in text_lower for word in ['diện tích', 'chu vi', 'thể tích']):
            methods.append('Áp dụng công thức hình học')
            if 'tam giác' in text_lower:
                methods.append('Công thức Heron (nếu biết 3 cạnh)')
        
        # Số học
        if any(word in text_lower for word in ['chia hết', 'ước', 'bội']):
            methods.append('Phân tích ra thừa số nguyên tố')
            methods.append('Sử dụng thuật toán Euclid')
        
        # Nếu không có phương pháp cụ thể
        if not methods:
            methods.append('Phân tích đề bài và xác định hướng giải')
            methods.append('Thử nghiệm với giá trị cụ thể')
        
        return methods

# Demo
if __name__ == "__main__":
    heuristic = MathHeuristics()
    
    test_texts = [
        "Giải phương trình bậc 2: x² - 5x + 6 = 0",
        "Tính diện tích tam giác ABC biết AB=3cm, AC=4cm, góc A=60 độ",
        "Tìm ƯCLN và BCNN của 24 và 36",
        "Chứng minh rằng với mọi số nguyên n, n² + n + 1 là số lẻ"
    ]
    
    print("=" * 60)
    print("DEMO MATH HEURISTICS")
    print("=" * 60)
    
    for i, text in enumerate(test_texts, 1):
        print(f"\n📝 Bài {i}: {text[:50]}...")
        level = heuristic.detect_vietnam_math_level(text)
        complexity = heuristic.calculate_math_complexity(text)
        methods = heuristic.suggest_solution_method(text)
        
        print(f"   📊 Cấp độ: {level}")
        print(f"   ⚡ Độ phức tạp: {complexity}/10")
        print(f"   🎯 Phương pháp đề xuất:")
        for method in methods:
            print(f"      • {method}")

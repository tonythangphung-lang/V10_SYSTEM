"""
FILE: V6_FORMAT_VALIDATOR.py
MÔ TẢ: Kiểm tra định dạng bài thi tự luận
"""

import re

class ExamFormatValidator:
    """KIỂM TRA ĐỊNH DẠNG BÀI THI"""
    
    def __init__(self):
        self.required_sections = ['Bài', 'Câu', 'Đáp án']
        self.common_formats = {
            'THCS': {
                'min_problems': 5,
                'max_problems': 10,
                'required_keywords': ['Bài', 'Câu', 'Giải']
            },
            'THPT': {
                'min_problems': 8,
                'max_problems': 15,
                'required_keywords': ['Câu', 'Đề', 'Lời giải']
            }
        }
    
    def validate_structure(self, text: str) -> dict:
        """
        KIỂM TRA CẤU TRÚC BÀI THI
        
        Returns:
            dict: Kết quả kiểm tra
        """
        results = {
            'is_valid': True,
            'missing_sections': [],
            'format_type': 'Unknown',
            'problem_count': 0,
            'warnings': []
        }
        
        # Đếm số bài
        problem_patterns = [
            r'Bài\s+\d+',
            r'Câu\s+\d+',
            r'Bài tập\s+\d+',
            r'Problem\s+\d+'
        ]
        
        problem_count = 0
        for pattern in problem_patterns:
            matches = re.findall(pattern, text)
            problem_count = max(problem_count, len(matches))
        
        results['problem_count'] = problem_count
        
        # Kiểm tra sections
        missing = []
        for section in self.required_sections:
            if section not in text:
                missing.append(section)
        
        results['missing_sections'] = missing
        
        if missing:
            results['is_valid'] = False
            results['warnings'].append(f"Thiếu các phần: {', '.join(missing)}")
        
        # Xác định định dạng
        if problem_count >= 8:
            results['format_type'] = 'THPT'
        elif problem_count >= 5:
            results['format_type'] = 'THCS'
        else:
            results['format_type'] = 'Không xác định'
            results['warnings'].append('Số lượng bài ít, có thể không phải đề thi hoàn chỉnh')
        
        # Kiểm tra độ dài
        word_count = len(text.split())
        if word_count < 100:
            results['is_valid'] = False
            results['warnings'].append('Đề thi quá ngắn')
        elif word_count > 5000:
            results['warnings'].append('Đề thi quá dài, có thể chứa nhiều nội dung không cần thiết')
        
        return results
    
    def extract_problems(self, text: str) -> list:
        """
        TRÍCH XUẤT CÁC BÀI TOÁN RIÊNG LẺ
        
        Returns:
            list: Danh sách các bài toán
        """
        problems = []
        
        # Pattern để tách bài
        split_patterns = [
            r'(?:Bài|Câu|Bài tập|Problem)\s+\d+[.:]',
            r'\n\d+[.)]',
            r'\n- '
        ]
        
        # Thử từng pattern
        for pattern in split_patterns:
            parts = re.split(pattern, text)
            if len(parts) > 2:  # Tìm thấy ít nhất 2 bài
                problems = [p.strip() for p in parts[1:] if p.strip()]
                break
        
        # Nếu không tách được, trả về toàn bộ text
        if not problems:
            problems = [text.strip()]
        
        return problems
    
    def validate_problem_format(self, problem_text: str) -> dict:
        """
        KIỂM TRA ĐỊNH DẠNG BÀI TOÁN ĐƠN LẺ
        """
        results = {
            'has_question': False,
            'has_numbers': False,
            'has_math_symbols': False,
            'is_complete': False,
            'score': 0
        }
        
        # Kiểm tra có câu hỏi không
        question_keywords = ['tìm', 'tính', 'giải', 'chứng minh', 'rút gọn']
        has_question = any(keyword in problem_text.lower() for keyword in question_keywords)
        results['has_question'] = has_question
        
        if has_question:
            results['score'] += 3
        
        # Kiểm tra có số không
        has_numbers = bool(re.search(r'\d+', problem_text))
        results['has_numbers'] = has_numbers
        
        if has_numbers:
            results['score'] += 2
        
        # Kiểm tra có ký hiệu toán không
        math_symbols = r'[+\-×÷=<>≤≥≠√∫∑∏∞π∈∉⊂⊆∪∩Δ∠∥⊥]'
        has_math_symbols = bool(re.search(math_symbols, problem_text))
        results['has_math_symbols'] = has_math_symbols
        
        if has_math_symbols:
            results['score'] += 2
        
        # Kiểm tra độ đầy đủ
        is_complete = (has_question and has_numbers) or (has_question and has_math_symbols)
        results['is_complete'] = is_complete
        
        if is_complete:
            results['score'] += 3
        
        # Đánh giá
        if results['score'] >= 8:
            results['rating'] = 'Tốt'
        elif results['score'] >= 5:
            results['rating'] = 'Trung bình'
        else:
            results['rating'] = 'Kém'
        
        return results

# Demo
if __name__ == "__main__":
    validator = ExamFormatValidator()
    
    sample_exam = """
    Bài 1: Tìm x biết: 2x + 3 = 11
    Bài 2: Tính diện tích hình vuông cạnh 5cm
    Bài 3: Giải phương trình: x² - 4x + 3 = 0
    Bài 4: Chứng minh định lý Pythagoras
    Bài 5: Tính tích phân từ 0 đến 1 của x² dx
    Đáp án:
    1. x = 4
    2. Diện tích = 25cm²
    3. x = 1 hoặc x = 3
    """
    
    print("=" * 60)
    print("DEMO FORMAT VALIDATOR")
    print("=" * 60)
    
    # Kiểm tra cấu trúc
    structure = validator.validate_structure(sample_exam)
    print("\n📋 KIỂM TRA CẤU TRÚC:")
    print(f"   Định dạng: {structure['format_type']}")
    print(f"   Số bài: {structure['problem_count']}")
    print(f"   Hợp lệ: {'✅' if structure['is_valid'] else '❌'}")
    
    if structure['warnings']:
        print(f"   Cảnh báo: {', '.join(structure['warnings'])}")
    
    # Trích xuất bài
    problems = validator.extract_problems(sample_exam)
    print(f"\n📝 TRÍCH XUẤT ĐƯỢC {len(problems)} BÀI:")
    
    for i, problem in enumerate(problems[:3], 1):
        print(f"\n   Bài {i}: {problem[:50]}...")
        validation = validator.validate_problem_format(problem)
        print(f"   Đánh giá: {validation['rating']} ({validation['score']}/10)")
        print(f"   Có câu hỏi: {'✅' if validation['has_question'] else '❌'}")
        print(f"   Có số: {'✅' if validation['has_numbers'] else '❌'}")
        print(f"   Có ký hiệu toán: {'✅' if validation['has_math_symbols'] else '❌'}")

"""
FILE: V6_STEP_ENFORCER.py
MÔ TẢ: Ép buộc hiển thị từng bước giải
"""

import re

class StepEnforcer:
    """ÉP BUỘC 5 BƯỚC TƯ DUY"""
    
    STEP_TEMPLATES = {
        'analysis': "Bước 1: Phân tích đề bài",
        'method': "Bước 2: Xác định phương pháp giải",
        'calculation': "Bước 3: Thực hiện tính toán",
        'verification': "Bước 4: Kiểm tra kết quả",
        'conclusion': "Bước 5: Kết luận"
    }
    
    DETAILED_TEMPLATES = {
        'analysis': [
            "- Đọc kỹ đề bài",
            "- Xác định yêu cầu chính",
            "- Ghi nhận dữ liệu đã cho",
            "- Xác định dữ liệu cần tìm"
        ],
        'method': [
            "- Lựa chọn phương pháp phù hợp",
            "- Lập kế hoạch giải từng bước",
            "- Dự đoán kết quả (nếu có thể)"
        ],
        'calculation': [
            "- Áp dụng công thức",
            "- Thực hiện tính toán chi tiết",
            "- Ghi rõ từng bước biến đổi"
        ],
        'verification': [
            "- Kiểm tra tính hợp lý của kết quả",
            "- Thử lại với phương pháp khác (nếu có thể)",
            "- Đánh giá độ chính xác"
        ],
        'conclusion': [
            "- Trình bày đáp án rõ ràng",
            "- Ghi chú quan trọng",
            "- Mở rộng (nếu có)"
        ]
    }
    
    def __init__(self, strict_mode: bool = True):
        self.strict_mode = strict_mode
        self.min_step_count = 5
        self.min_chars_per_step = 20
    
    def enforce(self, solution: str, problem: str = None) -> str:
        """
        ÉP BUỘC LỜI GIẢI PHẢI CÓ ĐỦ BƯỚC
        
        Args:
            solution: Lời giải hiện tại
            problem: Bài toán (nếu có)
            
        Returns:
            str: Lời giải đã được enforce
        """
        if self._is_well_structured(solution):
            return solution
        
        # Kiểm tra số bước
        step_count = self._count_steps(solution)
        
        if step_count >= self.min_step_count and self._has_detail_per_step(solution):
            return solution
        
        # Nếu không đủ → thêm bước
        return self._add_missing_steps(solution, problem)
    
    def _is_well_structured(self, solution: str) -> bool:
        """KIỂM TRA CẤU TRÚC TỐT"""
        # Kiểm tra có đánh số bước không
        has_numbered_steps = bool(re.search(r'Bước \d+|bước \d+|\d+[.)]', solution, re.IGNORECASE))
        
        # Kiểm tra độ dài
        has_sufficient_length = len(solution) >= 200
        
        # Kiểm tra chi tiết
        has_details = self._has_detail_per_step(solution)
        
        return has_numbered_steps and has_sufficient_length and has_details
    
    def _count_steps(self, solution: str) -> int:
        """ĐẾM SỐ BƯỚC TRONG LỜI GIẢI"""
        step_patterns = [
            r'Bước \d+',
            r'bước \d+',
            r'\d+[.)]\s',
            r'-\s*Bước',
            r'\*+\s*Bước'
        ]
        
        max_count = 0
        for pattern in step_patterns:
            matches = re.findall(pattern, solution, re.IGNORECASE)
            max_count = max(max_count, len(matches))
        
        return max_count
    
    def _has_detail_per_step(self, solution: str) -> bool:
        """KIỂM TRA MỖI BƯỚC CÓ CHI TIẾT KHÔNG"""
        # Tách các bước
        lines = solution.split('\n')
        step_lines = [line for line in lines if re.search(r'Bước \d+|\d+[.)]', line, re.IGNORECASE)]
        
        if not step_lines:
            return False
        
        # Kiểm tra mỗi bước có đủ chi tiết không
        for step_line in step_lines:
            # Tìm dòng tiếp theo để xem có chi tiết không
            line_idx = lines.index(step_line)
            if line_idx + 1 < len(lines):
                next_line = lines[line_idx + 1].strip()
                if next_line and len(next_line) > self.min_chars_per_step:
                    continue
                else:
                    return False
        
        return True
    
    def _add_missing_steps(self, solution: str, problem: str = None) -> str:
        """THÊM CÁC BƯỚC CÒN THIẾU"""
        current_steps = self._count_steps(solution)
        missing_count = self.min_step_count - current_steps
        
        if missing_count <= 0:
            return solution
        
        # Xác định bước nào còn thiếu
        existing_step_nums = self._get_existing_step_numbers(solution)
        missing_step_nums = [i for i in range(1, self.min_step_count + 1) if i not in existing_step_nums]
        
        # Tạo template bổ sung
        additional_steps = "\n\n" + "=" * 50 + "\n"
        additional_steps += "CẦN BỔ SUNG CÁC BƯỚC SAU:\n"
        additional_steps += "=" * 50 + "\n\n"
        
        for step_num in missing_step_nums[:missing_count]:
            step_key = list(self.STEP_TEMPLATES.keys())[step_num - 1]
            step_title = self.STEP_TEMPLATES[step_key]
            step_details = self.DETAILED_TEMPLATES[step_key]
            
            additional_steps += f"{step_title}\n"
            for detail in step_details:
                additional_steps += f"  {detail}\n"
            
            # Thêm gợi ý cụ thể nếu có bài toán
            if problem and step_key == 'analysis':
                additional_steps += f"\n  Gợi ý phân tích cho bài: {problem[:50]}...\n"
            
            additional_steps += "\n"
        
        return solution + additional_steps
    
    def _get_existing_step_numbers(self, solution: str) -> list:
        """LẤY SỐ THỨ TỰ CÁC BƯỚC HIỆN CÓ"""
        step_numbers = []
        
        patterns = [
            (r'Bước (\d+)', 1),
            (r'bước (\d+)', 1),
            (r'(\d+)[.)]\s', 1)
        ]
        
        for pattern, group_idx in patterns:
            matches = re.findall(pattern, solution, re.IGNORECASE)
            for match in matches:
                try:
                    step_num = int(match) if isinstance(match, str) else int(match[group_idx - 1])
                    step_numbers.append(step_num)
                except:
                    pass
        
        return sorted(set(step_numbers))
    
    def calculate_structure_score(self, solution: str) -> float:
        """
        TÍNH ĐIỂM CẤU TRÚC (0-1)
        
        Returns:
            float: Điểm cấu trúc, càng cao càng tốt
        """
        score = 0.0
        
        # Điểm cho số bước
        step_count = self._count_steps(solution)
        step_score = min(step_count / self.min_step_count, 1.0)
        score += step_score * 0.4
        
        # Điểm cho chi tiết
        if self._has_detail_per_step(solution):
            score += 0.3
        
        # Điểm cho độ dài
        length_score = min(len(solution) / 300, 1.0)  # 300 chars là đủ dài
        score += length_score * 0.3
        
        return min(score, 1.0)
    
    def generate_structured_solution(self, problem: str) -> str:
        """TẠO LỜI GIẢI CÓ CẤU TRÚC TỪ BÀI TOÁN"""
        structured = "=" * 60 + "\n"
        structured += "LỜI GIẢI CÓ CẤU TRÚC\n"
        structured += "=" * 60 + "\n\n"
        
        structured += f"BÀI TOÁN: {problem}\n\n"
        
        for step_key, step_title in self.STEP_TEMPLATES.items():
            structured += step_title + "\n"
            
            # Thêm chi tiết
            for detail in self.DETAILED_TEMPLATES[step_key]:
                structured += f"  {detail}\n"
            
            # Thêm placeholder cho nội dung cụ thể
            structured += f"  [Nội dung cụ thể cho bước này...]\n\n"
        
        structured += "=" * 60 + "\n"
        structured += "KẾT LUẬN: [Đáp án cuối cùng...]\n"
        structured += "=" * 60
        
        return structured

# Demo
if __name__ == "__main__":
    enforcer = StepEnforcer(strict_mode=True)
    
    test_solutions = [
        # Giải quá ngắn
        "Đáp án là x = 5",
        
        # Có bước nhưng thiếu chi tiết
        """Bước 1: Phân tích
Bước 2: Giải
Kết quả: 10""",
        
        # Giải tốt
        """Bước 1: Phân tích đề bài
- Đề yêu cầu tìm x trong phương trình 2x + 3 = 11
- Phương trình bậc nhất một ẩn

Bước 2: Xác định phương pháp
- Sử dụng phương pháp chuyển vế
- Chuyển 3 sang vế phải

Bước 3: Tính toán
2x + 3 = 11
2x = 11 - 3
2x = 8
x = 8 / 2
x = 4

Bước 4: Kiểm tra
Thay x = 4 vào: 2*4 + 3 = 8 + 3 = 11 ✓

Bước 5: Kết luận
Vậy x = 4""",
        
        # Giải trung bình
        """1. Chuyển vế: 2x = 11 - 3
2. Tính: 2x = 8
3. Chia: x = 4
Đáp số: x = 4"""
    ]
    
    print("=" * 60)
    print("DEMO STEP ENFORCER")
    print("=" * 60)
    
    problem = "Tìm x biết: 2x + 3 = 11"
    
    for i, solution in enumerate(test_solutions, 1):
        print(f"\n{'='*40}")
        print(f"GIẢI PHÁP {i}:")
        print(f"{'='*40}")
        print(f"Input: {solution[:100]}...\n")
        
        # Tính điểm
        score = enforcer.calculate_structure_score(solution)
        print(f"📊 Structure Score: {score:.2%}")
        
        # Ép buộc cấu trúc
        enforced = enforcer.enforce(solution, problem)
        
        if enforced != solution:
            print("\n⚠️ ĐÃ ÁP DỤNG STEP ENFORCEMENT:")
            print("-" * 40)
            print(enforced)
        else:
            print("\n✅ ĐÃ ĐẠT CHUẨN CẤU TRÚC")

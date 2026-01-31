"""
FILE: V6_ANTI_LAZY_CORE.py
MÔ TẢ: Core cơ chế chống lười
"""

import re

class AntiLazyCore:
    """CORE CHỐNG LƯỜI - BẮT BUỘC AI PHẢI SUY NGHĨ"""
    
    def __init__(self):
        self.required_steps = 5
        self.min_solution_length = 100
        self.lazy_patterns = [
            r'đáp án là\s*\d+',
            r'kết quả\s*:',
            r'vậy\s+[a-z]+\s+=\s+\d+'
        ]
    
    def enforce_thinking(self, solution: str) -> str:
        """Ép AI phải hiển thị tư duy từng bước"""
        if not solution:
            return self._generate_forced_template()
        
        if self._is_lazy(solution):
            return self._force_redo(solution)
        
        if self._count_steps(solution) < self.required_steps:
            return self._add_missing_steps(solution)
        
        return solution
    
    def _is_lazy(self, solution: str) -> bool:
        """PHÁT HIỆN LAZY AI"""
        if len(solution) < self.min_solution_length:
            return True
        
        for pattern in self.lazy_patterns:
            if re.search(pattern, solution, re.IGNORECASE):
                return True
        
        return False
    
    def _count_steps(self, solution: str) -> int:
        """ĐẾM SỐ BƯỚC TRONG LỜI GIẢI"""
        step_patterns = [
            r'Bước \d+',
            r'\d+[.)]',
            r'- ',
            r'\* '
        ]
        
        max_count = 0
        for pattern in step_patterns:
            matches = len(re.findall(pattern, solution))
            max_count = max(max_count, matches)
        
        return max_count if max_count > 0 else 1
    
    def _generate_forced_template(self) -> str:
        """TẠO TEMPLATE ÉP BUỘC SUY NGHĨ"""
        return """
        BƯỚC 1: PHÂN TÍCH ĐỀ BÀI
        - Đọc và hiểu đề bài
        - Xác định yêu cầu chính
        
        BƯỚC 2: XÁC ĐỊNH PHƯƠNG PHÁP GIẢI
        - Chọn phương pháp phù hợp
        - Lập kế hoạch giải
        
        BƯỚC 3: THỰC HIỆN TÍNH TOÁN
        - Áp dụng công thức
        - Tính toán chi tiết
        
        BƯỚC 4: KIỂM TRA KẾT QUẢ
        - Xem xét tính hợp lý
        - Kiểm tra lại từng bước
        
        BƯỚC 5: KẾT LUẬN
        - Trình bày đáp án
        - Ghi chú quan trọng
        """
    
    def _force_redo(self, solution: str) -> str:
        """BUỘC LÀM LẠI VỚI YÊU CẦU CAO HƠN"""
        return f"""
        ⚠️ PHÁT HIỆN LỜI GIẢI THIẾU CHI TIẾT
        
        Lời giải hiện tại (quá ngắn/thiếu bước):
        {solution[:200]}...
        
        YÊU CẦU LÀM LẠI:
        1. Phải có đủ 5 bước
        2. Mỗi bước phải có giải thích
        3. Không được bỏ qua tính toán trung gian
        
        LÀM LẠI:
        {self._generate_forced_template()}
        """
    
    def _add_missing_steps(self, solution: str) -> str:
        """THÊM BƯỚC CÒN THIẾU"""
        current_steps = self._count_steps(solution)
        missing = self.required_steps - current_steps
        
        additional_steps = ""
        for i in range(current_steps + 1, self.required_steps + 1):
            additional_steps += f"\nBƯỚC {i}: CHI TIẾT BỔ SUNG\n- Cần thêm giải thích cho bước này\n"
        
        return solution + additional_steps
    
    def calculate_laziness_score(self, solution: str) -> float:
        """TÍNH ĐIỂM LƯỜI (0-1, càng cao càng lười)"""
        score = 0.0
        
        # Trừ điểm cho giải ngắn
        if len(solution) < 100:
            score += 0.4
        
        # Trừ điểm cho thiếu bước
        step_count = self._count_steps(solution)
        if step_count < 3:
            score += 0.3
        
        # Trừ điểm cho pattern lười
        for pattern in self.lazy_patterns:
            if re.search(pattern, solution):
                score += 0.3
                break
        
        return min(score, 1.0)

# Demo
if __name__ == "__main__":
    checker = AntiLazyCore()
    
    test_solutions = [
        "Đáp án là 5",  # Rất lười
        "x = 10",  # Lười
        "Bước 1: Tính A\nBước 2: Tính B\nKết quả: 15",  # Thiếu bước
        "Bước 1: Phân tích...\nBước 2: Tính...\nBước 3: Kiểm tra...\nBước 4: Kết luận..."  # Tốt
    ]
    
    print("=" * 60)
    print("DEMO ANTI-LAZY CORE")
    print("=" * 60)
    
    for i, sol in enumerate(test_solutions, 1):
        print(f"\n📝 Giải pháp {i}: {sol[:50]}...")
        print(f"📊 Laziness Score: {checker.calculate_laziness_score(sol):.2%}")
        
        enforced = checker.enforce_thinking(sol)
        if enforced != sol:
            print("⚠️ ĐÃ ÁP DỤNG ANTI-LAZY:")
            print(enforced[:200] + "..." if len(enforced) > 200 else enforced)

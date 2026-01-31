"""
FILE: V6_LAZINESS_DETECTOR.py
MÔ TẢ: Phát hiện AI lười bằng ML đơn giản
"""

import re
from typing import List, Dict

class LazinessDetector:
    """PHÁT HIỆN LAZY AI BẰNG PATTERN MATCHING"""
    
    def __init__(self):
        # PATTERN LAZY (càng nhiều match càng lười)
        self.lazy_patterns = [
            # Chỉ đưa đáp án
            (r'đáp án là\s*\d+', 0.8),
            (r'kết quả\s*:\s*\d+', 0.7),
            (r'vậy\s+[a-z]+\s+=\s+\d+', 0.6),
            
            # Thiếu giải thích
            (r'do đó\s*\d+', 0.5),
            (r'suy ra\s*\d+', 0.5),
            (r'ta có\s*\d+', 0.4),
            
            # Quá ngắn
            (r'^.{0,50}$', 0.9),  # Dưới 50 ký tự
            (r'^.{0,100}$', 0.6),  # Dưới 100 ký tự
            
            # Thiếu bước
            (r'bước\s*\d+.*bước\s*\d+', -0.3),  # Có nhiều bước → trừ điểm lười
            (r'Bước \d+.*Bước \d+', -0.4),  # Có bước đánh số → trừ điểm
        ]
        
        # CHẤT LƯỢNG TỐT (càng nhiều match càng tốt)
        self.quality_patterns = [
            (r'phân tích.*đề', 0.3),
            (r'xác định.*phương pháp', 0.3),
            (r'kiểm tra.*kết quả', 0.3),
            (r'kết luận.*đầy đủ', 0.2),
            (r'công thức.*áp dụng', 0.2),
            (r'giải thích.*chi tiết', 0.4),
        ]
    
    def detect_laziness(self, solution: str) -> Dict:
        """
        PHÁT HIỆN ĐỘ LƯỜI CỦA AI
        
        Returns:
            Dict: Kết quả phát hiện
        """
        solution_lower = solution.lower()
        
        # Tính điểm lazy
        lazy_score = 0.0
        lazy_matches = []
        
        for pattern, weight in self.lazy_patterns:
            matches = re.findall(pattern, solution_lower, re.DOTALL)
            if matches:
                lazy_score += weight * len(matches)
                lazy_matches.append({
                    'pattern': pattern,
                    'matches': matches[:3],  # Lấy 3 match đầu
                    'weight': weight
                })
        
        # Tính điểm quality
        quality_score = 0.0
        quality_matches = []
        
        for pattern, weight in self.quality_patterns:
            matches = re.findall(pattern, solution_lower)
            if matches:
                quality_score += weight * len(matches)
                quality_matches.append({
                    'pattern': pattern,
                    'matches': matches[:3],
                    'weight': weight
                })
        
        # Chuẩn hóa điểm
        total_lazy_weight = sum(abs(w) for p, w in self.lazy_patterns if w > 0)
        total_quality_weight = sum(w for p, w in self.quality_patterns)
        
        normalized_lazy = min(lazy_score / total_lazy_weight if total_lazy_weight > 0 else 0, 1.0)
        normalized_quality = min(quality_score / total_quality_weight if total_quality_weight > 0 else 0, 1.0)
        
        # Điểm tổng hợp (càng cao càng lười)
        final_score = normalized_lazy * 0.7 + (1 - normalized_quality) * 0.3
        
        # Phân loại
        if final_score >= 0.7:
            category = 'HIGH_LAZINESS'
            suggestion = 'Cần giải lại với đầy đủ bước'
        elif final_score >= 0.4:
            category = 'MEDIUM_LAZINESS'
            suggestion = 'Cần bổ sung chi tiết'
        elif final_score >= 0.2:
            category = 'LOW_LAZINESS'
            suggestion = 'Có thể cải thiện thêm'
        else:
            category = 'GOOD'
            suggestion = 'Giải pháp tốt'
        
        return {
            'laziness_score': final_score,
            'normalized_lazy': normalized_lazy,
            'normalized_quality': normalized_quality,
            'category': category,
            'suggestion': suggestion,
            'details': {
                'lazy_matches': lazy_matches[:5],  # Lấy 5 match đầu
                'quality_matches': quality_matches[:5],
                'solution_length': len(solution),
                'word_count': len(solution.split())
            }
        }
    
    def analyze_solution_structure(self, solution: str) -> Dict:
        """
        PHÂN TÍCH CẤU TRÚC LỜI GIẢI
        """
        structure = {
            'has_steps': False,
            'step_count': 0,
            'has_calculations': False,
            'has_explanations': False,
            'has_conclusion': False,
            'structure_score': 0.0
        }
        
        # Kiểm tra có bước không
        step_patterns = [
            r'Bước \d+',
            r'bước \d+',
            r'\d+[.)]\s',
            r'- Bước',
            r'\* Bước'
        ]
        
        for pattern in step_patterns:
            matches = re.findall(pattern, solution, re.IGNORECASE)
            if matches:
                structure['has_steps'] = True
                structure['step_count'] = max(structure['step_count'], len(matches))
                break
        
        # Kiểm tra có tính toán không
        calculation_patterns = [
            r'\d+\s*[+\-×÷]\s*\d+',
            r'=\s*\d+',
            r'tính.*\d+',
            r'kết quả.*\d+'
        ]
        
        for pattern in calculation_patterns:
            if re.search(pattern, solution, re.IGNORECASE):
                structure['has_calculations'] = True
                break
        
        # Kiểm tra có giải thích không
        explanation_keywords = ['vì', 'do', 'nên', 'từ', 'theo', 'áp dụng', 'công thức']
        explanation_count = sum(1 for word in explanation_keywords if word in solution.lower())
        structure['has_explanations'] = explanation_count >= 2
        
        # Kiểm tra có kết luận không
        conclusion_patterns = [
            r'vậy.*[=:]\s*\d+',
            r'kết luận.*\d+',
            r'đáp án.*\d+',
            r'do đó.*\d+'
        ]
        
        for pattern in conclusion_patterns:
            if re.search(pattern, solution, re.IGNORECASE):
                structure['has_conclusion'] = True
                break
        
        # Tính điểm cấu trúc
        structure_score = 0.0
        if structure['has_steps']:
            structure_score += 0.3
            structure_score += min(structure['step_count'] / 10, 0.2)  # Tối đa 0.2
        
        if structure['has_calculations']:
            structure_score += 0.2
        
        if structure['has_explanations']:
            structure_score += 0.3
        
        if structure['has_conclusion']:
            structure_score += 0.2
        
        structure['structure_score'] = structure_score
        
        return structure
    
    def generate_feedback(self, solution: str, laziness_result: Dict) -> str:
        """
        TẠO FEEDBACK CHI TIẾT
        """
        feedback = []
        
        # Header
        feedback.append("=" * 60)
        feedback.append("📋 PHÂN TÍCH CHẤT LƯỢNG LỜI GIẢI")
        feedback.append("=" * 60)
        
        # Điểm số
        feedback.append(f"\n📊 ĐÁNH GIÁ:")
        feedback.append(f"• Điểm lười: {laziness_result['laziness_score']:.2%}")
        feedback.append(f"• Phân loại: {laziness_result['category']}")
        feedback.append(f"• Gợi ý: {laziness_result['suggestion']}")
        
        # Phân tích cấu trúc
        structure = self.analyze_solution_structure(solution)
        feedback.append(f"\n🏗️ CẤU TRÚC:")
        feedback.append(f"• Có bước giải: {'✅' if structure['has_steps'] else '❌'}")
        if structure['has_steps']:
            feedback.append(f"• Số bước: {structure['step_count']}")
        feedback.append(f"• Có tính toán: {'✅' if structure['has_calculations'] else '❌'}")
        feedback.append(f"• Có giải thích: {'✅' if structure['has_explanations'] else '❌'}")
        feedback.append(f"• Có kết luận: {'✅' if structure['has_conclusion'] else '❌'}")
        feedback.append(f"• Điểm cấu trúc: {structure['structure_score']:.2%}")
        
        # Chi tiết phát hiện
        if laziness_result['details']['lazy_matches']:
            feedback.append(f"\n⚠️ PHÁT HIỆN VẤN ĐỀ:")
            for match in laziness_result['details']['lazy_matches'][:3]:
                pattern = match['pattern'][:50] + "..." if len(match['pattern']) > 50 else match['pattern']
                feedback.append(f"• Pattern: {pattern}")
                if match['matches']:
                    sample = str(match['matches'][0])[:50] + "..." if len(str(match['matches'][0])) > 50 else str(match['matches'][0])
                    feedback.append(f"  Ví dụ: {sample}")
        
        # Đề xuất cải thiện
        feedback.append(f"\n🎯 ĐỀ XUẤT CẢI THIỆN:")
        
        if laziness_result['laziness_score'] > 0.5:
            feedback.append("1. Thêm từng bước giải chi tiết")
            feedback.append("2. Giải thích lý do cho mỗi bước")
            feedback.append("3. Kiểm tra lại kết quả")
            feedback.append("4. Viết kết luận đầy đủ")
        elif not structure['has_steps']:
            feedback.append("1. Tổ chức lời giải thành các bước")
            feedback.append("2. Đánh số các bước rõ ràng")
            feedback.append("3. Mỗi bước cần có giải thích ngắn")
        elif not structure['has_explanations']:
            feedback.append("1. Thêm giải thích cho các bước")
            feedback.append("2. Giải thích tại sao chọn phương pháp này")
            feedback.append("3. Liên hệ với kiến thức đã học")
        
        feedback.append("\n" + "=" * 60)
        
        return "\n".join(feedback)

# Demo
if __name__ == "__main__":
    detector = LazinessDetector()
    
    test_solutions = [
        # Rất lười
        "Đáp án là 42",
        
        # Lười vừa
        "2x + 3 = 11 => 2x = 8 => x = 4",
        
        # Tạm được
        """Bước 1: 2x + 3 = 11
Bước 2: 2x = 8
Bước 3: x = 4
Đáp số: x = 4""",
        
        # Tốt
        """Bước 1: Phân tích đề
- Phương trình bậc nhất: 2x + 3 = 11
- Cần tìm giá trị của x

Bước 2: Giải phương trình
2x + 3 = 11
2x = 11 - 3  (chuyển vế)
2x = 8

Bước 3: Tìm x
x = 8 ÷ 2  (chia cả hai vế cho 2)
x = 4

Bước 4: Kiểm tra
Thay x = 4 vào: 2*4 + 3 = 8 + 3 = 11 ✓

Bước 5: Kết luận
Vậy nghiệm của phương trình là x = 4""",
        
        # Rất tốt
        """PHÂN TÍCH ĐỀ BÀI:
Bài toán yêu cầu giải phương trình bậc nhất một ẩn: 2x + 3 = 11

PHƯƠNG PHÁP GIẢI:
Sử dụng phương pháp chuyển vế để đưa phương trình về dạng ax = b

LỜI GIẢI CHI TIẾT:
1. Ta có phương trình: 2x + 3 = 11
2. Chuyển 3 sang vế phải (đổi dấu): 2x = 11 - 3
3. Tính vế phải: 2x = 8
4. Chia cả hai vế cho 2: x = 8 ÷ 2
5. Tính kết quả: x = 4

KIỂM TRA:
Thay x = 4 vào phương trình ban đầu:
2*4 + 3 = 8 + 3 = 11 (đúng)

KẾT LUẬN:
Nghiệm của phương trình là x = 4"""
    ]
    
    print("=" * 60)
    print("DEMO LAZINESS DETECTOR")
    print("=" * 60)
    
    for i, solution in enumerate(test_solutions, 1):
        print(f"\n{'='*50}")
        print(f"GIẢI PHÁP {i}:")
        print(f"{'='*50}")
        print(f"{solution[:100]}..." if len(solution) > 100 else solution)
        print(f"{'='*50}")
        
        # Phát hiện laziness
        result = detector.detect_laziness(solution)
        
        print(f"\n📊 KẾT QUẢ PHÂN TÍCH:")
        print(f"• Laziness Score: {result['laziness_score']:.2%}")
        print(f"• Category: {result['category']}")
        print(f"• Suggestion: {result['suggestion']}")
        
        # Phân tích cấu trúc
        structure = detector.analyze_solution_structure(solution)
        print(f"• Structure Score: {structure['structure_score']:.2%}")
        print(f"• Step Count: {structure['step_count']}")
        
        # Tạo feedback nếu cần
        if result['laziness_score'] > 0.3:
            print(f"\n💡 FEEDBACK:")
            feedback = detector.generate_feedback(solution, result)
            print(feedback[:300] + "..." if len(feedback) > 300 else feedback)

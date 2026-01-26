# FILE: core/reconstructor.py

import json
from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class Step:
    """Một bước trong lời giải học sinh"""
    step_num: int
    title: str
    content: str
    standard_score: float
    has_figure: bool = False
    has_condition: bool = False
    has_unit: bool = False
    has_conclusion: bool = False

class StudentThinkingReconstructor:
    """
    NHIỆM VỤ: Tái hiện tư duy học sinh + So sánh với ADN
    
    TRIẾT LÝ:
    - Hiểu học sinh như thầy giỏi hiểu học sinh
    - Reverse Reasoning: Từ kết luận → hiểu ý tưởng
    - Chia bước công bằng theo TH1-TH6
    - So sánh với chuẩn ADN để tìm điểm mạnh/yếu
    """
    
    def __init__(self):
        self.TH_RULES = {
            "TH1": {"name": "Hình học 1 câu", "steps": 20, "figure_percent": 0.15},
            "TH2": {"name": "Đại số (PT, hệ)", "steps": 10, "figure_percent": 0},
            "TH3": {"name": "Câu 1.5-5đ", "step_size": 0.5},
            "TH4": {"name": "Câu 1.0-1.5đ", "step_size": 0.25},
            "TH5": {"name": "Câu 0.5-1.0đ", "step_size": 0.125},
            "TH6": {"name": "Bài nghi ngờ", "steps": 50}
        }
    
    def reconstruct(self, student_analysis: Dict, adn_solution: Dict) -> Dict:
        """
        PIPELINE TÁI HIỆN:
        
        BƯỚC 1: Vẽ sơ đồ tư duy học sinh
        BƯỚC 2: Chia nhỏ thành 10-20 bước
        BƯỚC 3: So sánh với ADN
        BƯỚC 4: Tìm điểm mạnh/yếu
        """
        
        # BƯỚC 1: VẼ SƠ ĐỒ TƯ DUY
        mindmap = self._build_student_mindmap(student_analysis)
        
        # BƯỚC 2: CHIA BƯỚC
        steps = self._divide_into_steps(student_analysis, adn_solution)
        
        # BƯỚC 3: SO SÁNH VỚI ADN
        comparison = self._compare_with_adn(steps, adn_solution)
        
        # BƯỚC 4: PHÂN TÍCH
        strengths = self._find_strengths(steps, adn_solution)
        weaknesses = self._find_weaknesses(steps, adn_solution)
        
        return {
            "student_mindmap": mindmap,
            "steps": steps,
            "comparison": comparison,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "total_steps": len(steps)
        }
    
    def _build_student_mindmap(self, analysis: Dict) -> Dict:
        """
        VẼ SƠ ĐỒ TƯ DUY HỌC SINH
        
        Sử dụng Reverse Reasoning:
        1. Đọc kết luận (pass2_reverse)
        2. Tìm ý tưởng chính
        3. Xây dựng cây tư duy ngược
        """
        
        # Lấy thông tin từ 5 lần đọc
        overview = analysis["pass1_overview"]
        reverse = analysis["pass2_reverse"]
        forward = analysis["pass3_forward"]
        reverse_full = analysis["pass4_reverse"]
        psychology = analysis["pass5_psychology"]
        
        # Xác định ý tưởng chính
        main_idea = reverse.get("main_idea", "Chưa xác định")
        
        # Xây dựng mind-map
        mindmap = {
            "root": "Bài toán",
            "main_idea": main_idea,
            "approach": reverse.get("approach", "Chưa xác định"),
            "branches": []
        }
        
        # Thêm các nhánh tư duy
        if overview.get("has_figure"):
            mindmap["branches"].append({
                "type": "Hình vẽ",
                "content": "Có hình vẽ hỗ trợ",
                "score_weight": 0.15
            })
        
        if overview.get("has_condition"):
            mindmap["branches"].append({
                "type": "Điều kiện",
                "content": forward.get("conditions", []),
                "score_weight": 0.1
            })
        
        # Thêm các bước logic chính
        key_steps = reverse_full.get("key_steps", [])
        for i, step in enumerate(key_steps):
            mindmap["branches"].append({
                "type": "Bước logic",
                "number": i + 1,
                "content": step,
                "score_weight": 0.75 / len(key_steps) if key_steps else 0
            })
        
        return mindmap
    
    def _divide_into_steps(self, analysis: Dict, adn_solution: Dict) -> List[Step]:
        """
        CHIA NHỎ THÀNH 10-20 BƯỚC
        
        QUY TẮC CHIA:
        TH1: Hình học 1 câu → 20 bước
        TH2: Đại số (PT, hệ) → 10 bước
        TH3: Câu 1.5-5đ → chia theo 0.5đ
        TH4: Câu 1.0-1.5đ → chia theo 0.25đ
        TH5: Câu 0.5-1.0đ → chia theo 0.125đ
        TH6: Bài nghi ngờ → 50 bước
        """
        
        # Xác định trường hợp
        problem_type = adn_solution.get("problem_type", "")
        max_score = adn_solution.get("max_score", 10.0)
        
        th_case = self._determine_th_case(problem_type, max_score)
        
        # Chia bước theo TH
        if th_case == "TH1":
            steps = self._divide_geometry(analysis, 20)
        elif th_case == "TH2":
            steps = self._divide_algebra(analysis, 10)
        elif th_case in ["TH3", "TH4", "TH5"]:
            step_size = self.TH_RULES[th_case]["step_size"]
            steps = self._divide_by_score(analysis, max_score, step_size)
        else:  # TH6
            steps = self._divide_suspicious(analysis, 50)
        
        return steps
    
    def _determine_th_case(self, problem_type: str, max_score: float) -> str:
        """Xác định trường hợp TH1-TH6"""
        
        if "hình học" in problem_type.lower():
            return "TH1"
        elif "đại số" in problem_type.lower() or "phương trình" in problem_type.lower():
            return "TH2"
        elif 1.5 <= max_score <= 5.0:
            return "TH3"
        elif 1.0 <= max_score < 1.5:
            return "TH4"
        elif 0.5 <= max_score < 1.0:
            return "TH5"
        else:
            return "TH6"
    
    def _divide_geometry(self, analysis: Dict, num_steps: int) -> List[Step]:
        """
        CHIA BƯỚC HÌNH HỌC (TH1)
        
        Nguyên tắc:
        - Bước 1-3: Hình vẽ (15% điểm)
        - Bước 4-20: Nội dung (85% điểm)
        """
        
        steps = []
        total_score = 10.0
        figure_score = total_score * 0.15
        content_score = total_score * 0.85
        
        # NHÓM 1: Hình vẽ (3 bước)
        steps.append(Step(
            step_num=1,
            title="Vẽ hình đúng hình dạng",
            content="Hình vẽ phản ánh đúng giả thiết đề bài",
            standard_score=figure_score * 0.4,
            has_figure=True
        ))
        
        steps.append(Step(
            step_num=2,
            title="Ký hiệu đầy đủ",
            content="Ghi đủ điểm, góc, đoạn thẳng theo đề",
            standard_score=figure_score * 0.3,
            has_figure=True
        ))
        
        steps.append(Step(
            step_num=3,
            title="Đường phụ hợp lý",
            content="Vẽ đường phụ (nếu cần) đúng hướng giải",
            standard_score=figure_score * 0.3,
            has_figure=True
        ))
        
        # NHÓM 2: Nội dung (17 bước)
        forward = analysis["pass3_forward"]
        key_steps = forward.get("key_logic_steps", [])
        
        step_score = content_score / 17 if len(key_steps) > 0 else content_score / 17
        
        for i in range(4, 21):
            step_content = key_steps[i-4] if i-4 < len(key_steps) else f"Bước logic {i-3}"
            
            steps.append(Step(
                step_num=i,
                title=f"Bước {i-3}",
                content=step_content,
                standard_score=step_score,
                has_condition=(i == 4),
                has_conclusion=(i == 20)
            ))
        
        return steps
    
    def _divide_algebra(self, analysis: Dict, num_steps: int) -> List[Step]:
        """
        CHIA BƯỚC ĐẠI SỐ (TH2)
        
        Nguyên tắc:
        - Không có hình vẽ
        - Chia đều 10 bước
        """
        
        steps = []
        total_score = 10.0
        step_score = total_score / num_steps
        
        forward = analysis["pass3_forward"]
        key_steps = forward.get("key_logic_steps", [])
        
        for i in range(1, num_steps + 1):
            step_content = key_steps[i-1] if i-1 < len(key_steps) else f"Bước {i}"
            
            steps.append(Step(
                step_num=i,
                title=f"Bước {i}",
                content=step_content,
                standard_score=step_score,
                has_condition=(i == 1),
                has_conclusion=(i == num_steps)
            ))
        
        return steps
    
    def _divide_by_score(self, analysis: Dict, max_score: float, step_size: float) -> List[Step]:
        """
        CHIA BƯỚC THEO ĐIỂM (TH3, TH4, TH5)
        
        Ví dụ:
        - Câu 2đ, chia 0.5đ → 4 bước
        - Câu 1đ, chia 0.25đ → 4 bước
        """
        
        num_steps = int(max_score / step_size)
        return self._divide_algebra(analysis, num_steps)
    
    def _divide_suspicious(self, analysis: Dict, num_steps: int) -> List[Step]:
        """
        CHIA BƯỚC BÀI NGHI NGỜ (TH6)
        
        Chia rất chi tiết để bắt lỗi chính xác
        """
        return self._divide_algebra(analysis, num_steps)
    
    def _compare_with_adn(self, steps: List[Step], adn_solution: Dict) -> Dict:
        """
        SO SÁNH VỚI LỜI GIẢI MẪU ADN
        
        So sánh:
        1. Hướng giải (đúng/sai hướng ADN)
        2. Các bước logic (thiếu/thừa/khác)
        3. Độ ngắn gọn
        """
        
        adn_steps = adn_solution.get("solution_steps", [])
        
        comparison = {
            "same_direction": self._check_same_direction(steps, adn_steps),
            "missing_steps": self._find_missing_steps(steps, adn_steps),
            "extra_steps": self._find_extra_steps(steps, adn_steps),
            "different_approach": self._check_different_approach(steps, adn_steps)
        }
        
        return comparison
    
    def _check_same_direction(self, student_steps: List[Step], adn_steps: List) -> bool:
        """Kiểm tra học sinh có đi đúng hướng ADN không"""
        
        # So sánh ý tưởng chính
        if len(student_steps) == 0 or len(adn_steps) == 0:
            return False
        
        # Lấy bước đầu và bước cuối
        student_first = student_steps[0].content
        student_last = student_steps[-1].content
        
        adn_first = adn_steps[0].get("content", "")
        adn_last = adn_steps[-1].get("content", "")
        
        # So sánh fuzzy
        from difflib import SequenceMatcher
        
        first_similarity = SequenceMatcher(None, student_first, adn_first).ratio()
        last_similarity = SequenceMatcher(None, student_last, adn_last).ratio()
        
        return (first_similarity > 0.6 or last_similarity > 0.6)
    
    def _find_missing_steps(self, student_steps: List[Step], adn_steps: List) -> List[str]:
        """Tìm bước học sinh thiếu so với ADN"""
        
        missing = []
        
        for adn_step in adn_steps:
            adn_content = adn_step.get("content", "")
            
            # Kiểm tra có bước tương tự trong bài học sinh không
            found = False
            for student_step in student_steps:
                from difflib import SequenceMatcher
                similarity = SequenceMatcher(None, student_step.content, adn_content).ratio()
                if similarity > 0.5:
                    found = True
                    break
            
            if not found:
                missing.append(adn_content)
        
        return missing
    
    def _find_extra_steps(self, student_steps: List[Step], adn_steps: List) -> List[str]:
        """Tìm bước học sinh thừa so với ADN"""
        
        extra = []
        
        for student_step in student_steps:
            # Kiểm tra có bước tương tự trong ADN không
            found = False
            for adn_step in adn_steps:
                from difflib import SequenceMatcher
                similarity = SequenceMatcher(None, student_step.content, adn_step.get("content", "")).ratio()
                if similarity > 0.5:
                    found = True
                    break
            
            if not found:
                extra.append(student_step.content)
        
        return extra
    
    def _check_different_approach(self, student_steps: List[Step], adn_steps: List) -> bool:
        """Kiểm tra học sinh có dùng cách khác không"""
        
        # Nếu thiếu hoặc thừa quá nhiều bước → cách khác
        missing = len(self._find_missing_steps(student_steps, adn_steps))
        extra = len(self._find_extra_steps(student_steps, adn_steps))
        
        total_diff = missing + extra
        total_adn = len(adn_steps)
        
        return (total_diff / total_adn > 0.5) if total_adn > 0 else False
    
    def _find_strengths(self, steps: List[Step], adn_solution: Dict) -> List[str]:
        """
        TÌM ĐIỂM MẠNH
        
        Để khen học sinh (sư phạm)
        """
        
        strengths = []
        
        # Kiểm tra hình vẽ
        has_figure = any(s.has_figure for s in steps)
        if has_figure:
            strengths.append("Có hình vẽ minh họa")
        
        # Kiểm tra điều kiện
        has_condition = any(s.has_condition for s in steps)
        if has_condition:
            strengths.append("Nêu điều kiện xác định")
        
        # Kiểm tra kết luận
        has_conclusion = any(s.has_conclusion for s in steps)
        if has_conclusion:
            strengths.append("Có kết luận rõ ràng")
        
        # Kiểm tra cách ngắn hơn ADN
        if len(steps) < len(adn_solution.get("solution_steps", [])):
            strengths.append("Lời giải ngắn gọn")
        
        return strengths
    
    def _find_weaknesses(self, steps: List[Step], adn_solution: Dict) -> List[str]:
        """
        TÌM ĐIỂM YẾU
        
        Để chỉ ra cho học sinh cải thiện
        """
        
        weaknesses = []
        
        # Kiểm tra thiếu hình vẽ
        has_figure = any(s.has_figure for s in steps)
        if not has_figure and "hình học" in adn_solution.get("problem_type", "").lower():
            weaknesses.append("Thiếu hình vẽ minh họa")
        
        # Kiểm tra thiếu điều kiện
        has_condition = any(s.has_condition for s in steps)
        if not has_condition:
            weaknesses.append("Chưa nêu điều kiện xác định")
        
        # Kiểm tra thiếu kết luận
        has_conclusion = any(s.has_conclusion for s in steps)
        if not has_conclusion:
            weaknesses.append("Chưa có kết luận rõ ràng")
        
        # Kiểm tra sai hướng
        comparison = self._compare_with_adn(steps, adn_solution)
        if not comparison["same_direction"]:
            weaknesses.append("Sai hướng giải so với ADN")
        
        return weaknesses


# TEST CASE
if __name__ == "__main__":
    reconstructor = StudentThinkingReconstructor()
    
    # Mock data
    student_analysis = {
        "pass1_overview": {"has_figure": True, "has_condition": True},
        "pass2_reverse": {"main_idea": "Chứng minh tam giác đồng dạng", "approach": "Góc - Góc"},
        "pass3_forward": {"key_logic_steps": ["Xét △ABC", "Có góc A chung", "Có góc B = góc D", "Suy ra △ABC ∼ △ADE"]},
        "pass4_reverse": {"key_steps": ["Kết luận", "Lập luận góc", "Xét tam giác"]},
        "pass5_psychology": {"confidence": "high"}
    }
    
    adn_solution = {
        "problem_type": "Hình học - Tam giác đồng dạng",
        "max_score": 10.0,
        "solution_steps": [
            {"step_num": 1, "content": "Vẽ hình"},
            {"step_num": 2, "content": "Xét △ABC và △ADE"},
            {"step_num": 3, "content": "Có góc A chung"},
            {"step_num": 4, "content": "Có góc B = góc D (gt)"},
            {"step_num": 5, "content": "Suy ra △ABC ∼ △ADE (g-g)"}
        ]
    }
    
    result = reconstructor.reconstruct(student_analysis, adn_solution)
    
    print("=== TÁI HIỆN TƯ DUY HỌC SINH ===")
    print(f"Số bước: {result['total_steps']}")
    print(f"Điểm mạnh: {result['strengths']}")
    print(f"Điểm yếu: {result['weaknesses']}")

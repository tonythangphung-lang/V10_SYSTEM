# ============================================
# MODULE 5: FAIR SCORER - TÍNH ĐIỂM CÔNG BẰNG
# ============================================

class FairScorer:
    """
    MODULE 5 - TINH HOA 19
    Tính điểm công bằng + Xếp loại
    """
    
    def __init__(self):
        self.ranking_thresholds = {
            "XUẤT SẮC": 9.75,
            "TỐT": 8.5,
            "ĐẠT": 7.75,
            "TẠM ỔN": 6.0,
            "CHƯA ĐẠT": 0.0
        }
        
    def calculate_score(self, student_steps: List[StudentStep], 
                       errors: List[ErrorEvidence], 
                       bonuses: List[Dict]) -> Dict:
        """
        TÍNH ĐIỂM 4 BƯỚC:
        1. Điểm chuẩn từng bước
        2. Trừ lỗi (không trừ lan)
        3. Cộng thưởng
        4. Áp luật đặc biệt
        """
        
        # BƯỚC 1: Điểm chuẩn
        step_scores = [step.standard_score for step in student_steps]
        total_standard = sum(step_scores)
        
        # BƯỚC 2: Trừ lỗi (không trừ lan truyền)
        error_deductions = self._apply_error_deductions(step_scores, errors)
        
        # BƯỚC 3: Cộng thưởng
        bonus_points = self._apply_bonuses(bonuses)
        
        # BƯỚC 4: Áp luật đặc biệt
        final_score = self._apply_special_rules(total_standard, error_deductions, 
                                               bonus_points, errors)
        
        # Xếp loại
        rank = self._determine_rank(final_score)
        
        return {
            "total_score": round(final_score, 2),
            "max_score": 10.0,
            "step_scores": step_scores,
            "error_deductions": error_deductions,
            "bonus_points": bonus_points,
            "rank": rank,
            "breakdown": self._get_score_breakdown(student_steps, errors, bonuses)
        }
    
    def _apply_error_deductions(self, step_scores: List[float], 
                               errors: List[ErrorEvidence]) -> float:
        """
        TRỪ LỖI - KHÔNG TRỪ LAN
        Mỗi lỗi chỉ trừ 1 lần, không trừ lan truyền
        """
        
        total_deduction = 0.0
        step_deductions = [0.0] * len(step_scores)
        
        # Nhóm lỗi theo bước
        step_errors = {}
        for error in errors:
            if error.is_propagated:
                continue  # Bỏ qua lỗi lan truyền
                
            step_num = error.step_num - 1
            if step_num < len(step_scores):
                if step_num not in step_errors:
                    step_errors[step_num] = []
                step_errors[step_num].append(error)
        
        # Tính trừ từng bước (không vượt quá điểm bước)
        for step_num, errors_in_step in step_errors.items():
            max_deduction = step_scores[step_num]
            step_deduction = sum(e.deduction for e in errors_in_step)
            
            # Không trừ quá điểm bước
            if step_deduction > max_deduction:
                step_deduction = max_deduction
                
            step_deductions[step_num] = step_deduction
            total_deduction += step_deduction
            
        return total_deduction
    
    def _apply_bonuses(self, bonuses: List[Dict]) -> float:
        """Áp dụng điểm thưởng"""
        total_bonus = 0.0
        for bonus in bonuses:
            # Kiểm tra không vượt quá 0.5đ tổng thưởng
            if total_bonus + bonus.get("bonus", 0) <= 0.5:
                total_bonus += bonus.get("bonus", 0)
        return total_bonus
    
    def _apply_special_rules(self, standard_score: float, 
                           deduction: float, bonus: float,
                           errors: List[ErrorEvidence]) -> float:
        """
        ÁP LUẬT ĐẶC BIỆT:
        1. Conceptual Error → max 5/10
        2. Không hình vẽ (P01) → trừ 15%
        3. Lỗi lan truyền → không trừ
        """
        
        base_score = standard_score - deduction + bonus
        
        # Luật 1: Conceptual Error
        conceptual_errors = [e for e in errors if e.is_conceptual]
        if conceptual_errors:
            base_score = min(base_score, 5.0)
            
        # Luật 2: Thiếu hình vẽ
        missing_figure = any(e.error_code == "P01" for e in errors)
        if missing_figure:
            base_score *= 0.85  # Trừ 15%
            
        # Đảm bảo trong khoảng 0-10
        return max(0.0, min(10.0, base_score))
    
    def _determine_rank(self, score: float) -> str:
        """Xếp loại"""
        for rank, threshold in self.ranking_thresholds.items():
            if score >= threshold:
                return rank
        return "CHƯA ĐẠT"
    
    def _get_score_breakdown(self, student_steps: List[StudentStep],
                           errors: List[ErrorEvidence], 
                           bonuses: List[Dict]) -> Dict:
        """Chi tiết điểm"""
        
        breakdown = {
            "steps": [],
            "errors_by_category": {},
            "bonuses_applied": []
        }
        
        # Chi tiết từng bước
        for i, step in enumerate(student_steps):
            step_errors = [e for e in errors if e.step_num == i+1 and not e.is_propagated]
            step_deduction = sum(e.deduction for e in step_errors)
            
            breakdown["steps"].append({
                "step": i+1,
                "standard_score": step.standard_score,
                "errors_count": len(step_errors),
                "deduction": step_deduction,
                "achieved_score": max(0, step.standard_score - step_deduction)
            })
        
        # Lỗi theo nhóm
        error_categories = {}
        for error in errors:
            if not error.is_propagated:
                category = error.error_code[0] if error.error_code else "OTHER"
                if category not in error_categories:
                    error_categories[category] = []
                error_categories[category].append({
                    "code": error.error_code,
                    "deduction": error.deduction,
                    "title": error.title
                })
        breakdown["errors_by_category"] = error_categories
        
        # Điểm thưởng
        for bonus in bonuses:
            breakdown["bonuses_applied"].append({
                "code": bonus.get("code", ""),
                "title": bonus.get("title", ""),
                "bonus": bonus.get("bonus", 0)
            })
            
        return breakdown

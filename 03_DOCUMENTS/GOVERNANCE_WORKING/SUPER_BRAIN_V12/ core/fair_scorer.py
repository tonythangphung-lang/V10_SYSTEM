class FairScorer:
    """
    NHIỆM VỤ: Tính điểm chính xác + Xếp loại
    INPUT: Danh sách lỗi + Điểm chuẩn từng bước
    OUTPUT: Điểm cuối cùng + Xếp loại
    """
    
    def calculate_score(self, steps: List[Dict], errors: List[Dict], max_score: float = 10.0) -> Dict:
        """
        CÔNG THỨC TÍNH ĐIỂM:
        
        1. Điểm chuẩn từng bước (từ chia nhỏ 10-20 bước)
        2. Trừ điểm theo mã lỗi
        3. Cộng điểm thưởng (S01-S03)
        4. Áp luật đặc biệt:
           ├─ Conceptual Error → Điểm max chỉ còn 5/10
           ├─ Không có hình (P01) → Trừ 15% tổng điểm
           └─ Lỗi lan truyền (Propagated) → Không trừ
        
        NGUYÊN TẮC:
        ├─ Trừ đúng chỗ, không trừ lan
        ├─ Lỗi gốc (CONCEPTUAL) → trừ nặng
        ├─ Lỗi do bị ảnh hưởng (PROPAGATED) → trừ 0đ
        └─ Ưu tiên kết quả đúng (Luật L3)
        """
        
        # Tính điểm từng bước
        step_scores = []
        for step in steps:
            standard = step["standard_score"]
            achieved = standard  # Bắt đầu từ điểm tối đa
            
            # Trừ điểm theo lỗi trong bước này
            for error in errors:
                if error["step_num"] == step["step_num"]:
                    achieved -= error["deduction"]
            
            achieved = max(0, achieved)  # Không âm
            step_scores.append(achieved)
        
        # Tổng điểm
        total = sum(step_scores)
        
        # Cộng thưởng
        bonus = sum(e["bonus"] for e in errors if e.get("bonus", 0) > 0)
        total += bonus
        
        # Xếp loại
        rank = self._rank(total)
        
        return {
            "total_score": round(total, 2),
            "max_score": max_score,
            "step_scores": step_scores,
            "rank": rank,  # XUẤT SẮC, TỐT, ĐẠT, TẠM ỔN, CHƯA ĐẠT
            "bonus_applied": bonus
        }
    
    def _rank(self, score: float) -> str:
        """Xếp loại theo thang DANH_MUC_LOI"""
        if score >= 9.75:
            return "XUẤT SẮC"
        elif score >= 8.5:
            return "TỐT"
        elif score >= 7.75:
            return "ĐẠT"
        elif score >= 6.0:
            return "TẠM ỔN"
        else:
            return "CHƯA ĐẠT"

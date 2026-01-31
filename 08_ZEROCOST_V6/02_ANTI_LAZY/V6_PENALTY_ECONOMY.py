"""
FILE: V6_PENALTY_ECONOMY.py
MÔ TẢ: Kinh tế phạt cho AI lười
"""

class PenaltyEconomy:
    """HỆ THỐNG PHẠT THÔNG MINH"""
    
    def apply_penalty(self, ai_id, laziness_score):
        """Áp dụng phạt cho AI lười"""
        penalties = {
            'high': 'Chỉ được giải bài khó',
            'medium': 'Thêm 2 phút chờ',
            'low': 'Cảnh cáo'
        }

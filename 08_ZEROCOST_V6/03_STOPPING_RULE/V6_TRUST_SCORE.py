"""
FILE: V6_TRUST_SCORE.py
MÔ TẢ: Tính điểm tin cậy tổng hợp
"""

class TrustScoreCalculator:
    """TÍNH ĐIỂM TIN CẬY ĐA CHIỀU"""
    
    def calculate(self, confidence, consistency, cross_val, sanity):
        """Tính trust score tổng hợp"""
        weights = [0.4, 0.3, 0.2, 0.1]
        factors = [confidence, consistency, cross_val, sanity]
        return sum(w * f for w, f in zip(weights, factors))

"""
FILE: V6_AI_ROUTER.py
MÔ TẢ: Router phân phối bài cho AI phù hợp
"""

class AIRouter:
    """ROUTER PHÂN PHỐI THÔNG MINH"""
    
    def route_problem(self, problem, complexity):
        """Phân phối bài cho AI phù hợp"""
        if complexity <= 3:
            return 'rule_engine'
        elif complexity <= 7:
            return 'small_ai_pool'
        else:
            return 'large_ai_router'

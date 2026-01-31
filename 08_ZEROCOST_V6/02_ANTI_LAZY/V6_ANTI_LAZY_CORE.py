"""
FILE: V6_ANTI_LAZY_CORE.py
MÔ TẢ: Core cơ chế chống lười
"""

class AntiLazyCore:
    """CORE CHỐNG LƯỜI - BẮT BUỘC AI PHẢI SUY NGHĨ"""
    
    def enforce_thinking(self, solution):
        """Ép AI phải hiển thị tư duy từng bước"""
        required_steps = 5
        if self._count_steps(solution) < required_steps:
            return self._force_redo(solution)

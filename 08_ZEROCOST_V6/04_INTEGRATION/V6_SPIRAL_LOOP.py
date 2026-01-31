"""
FILE: V6_SPIRAL_LOOP.py
MÔ TẢ: Vòng xoáy ốc 3 tầng
"""

class SpiralLoop:
    """VÒNG XOÁY ỐC 3 TẦNG"""
    
    def spiral_process(self, problem):
        """Xử lý theo vòng xoáy"""
        for level in [1, 2, 3]:
            result = self._process_level(problem, level)
            if result['confidence'] > self._get_threshold(level):
                return result
        return result  # Trả về kết quả tốt nhất

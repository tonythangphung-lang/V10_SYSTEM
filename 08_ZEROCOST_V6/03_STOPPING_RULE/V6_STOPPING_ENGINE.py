"""
FILE: V6_STOPPING_ENGINE.py
MÔ TẢ: Engine quyết định khi nào dừng
"""

class StoppingEngine:
    """ĐỘNG CƠ DỪNG THÔNG MINH"""
    
    def should_stop(self, confidence, cycle, time_elapsed):
        """Quyết định có dừng không"""
        thresholds = {
            1: 0.99,  # Vòng 1: 99%
            2: 0.97,  # Vòng 2: 97%
            3: 0.95   # Vòng 3: 95%
        }
        return confidence >= thresholds.get(cycle, 0.90)

"""
FILE: V6_ESCALATION_ENGINE.py
MÔ TẢ: Engine leo thang thông minh
"""

class EscalationEngine:
    """ENGINE QUYẾT ĐỊNH LEO THANG"""
    
    ESCALATION_RULES = [
        {'condition': 'confidence < 0.95', 'to_level': 2},
        {'condition': 'complexity > 5', 'to_level': 3},
        {'condition': 'time > 10s', 'to_level': 2}
    ]

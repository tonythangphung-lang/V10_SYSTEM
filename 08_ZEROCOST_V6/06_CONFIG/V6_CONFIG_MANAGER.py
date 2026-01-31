FILE: V6_CONFIG_MANAGER.py
MÔ TẢ: Quản lý cấu hình hệ thống
"""

class ConfigManager:
    """QUẢN LÝ CẤU HÌNH"""
    
    DEFAULT_CONFIG = {
        'rule_engine': {
            'confidence_threshold': 0.95,
            'max_processing_time': 2.0
        },
        'ai_pool': {
            'models': ['algebra', 'geometry', 'calculus'],
            'timeout': 5.0
        }
    }

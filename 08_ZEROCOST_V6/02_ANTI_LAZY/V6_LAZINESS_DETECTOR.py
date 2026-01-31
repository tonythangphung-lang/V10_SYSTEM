"""
FILE: V6_LAZINESS_DETECTOR.py
MÔ TẢ: Phát hiện AI lười bằng ML đơn giản
"""

class LazinessDetector:
    """PHÁT HIỆN LAZY AI"""
    
    LAZY_PATTERNS = [
        r'đáp án là\s*\d+',  # Chỉ đưa đáp án
        r'kết quả\s*:',     # Thiếu giải thích
        r'vậy\s+[a-z]+\s+=\s+\d+'  # Kết luận đột ngột
    ]

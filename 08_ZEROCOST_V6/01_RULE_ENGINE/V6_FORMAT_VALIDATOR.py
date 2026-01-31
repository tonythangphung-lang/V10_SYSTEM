"""
FILE: V6_FORMAT_VALIDATOR.py
MÔ TẢ: Kiểm tra định dạng bài thi tự luận
"""

class ExamFormatValidator:
    """KIỂM TRA ĐỊNH DẠNG BÀI THI"""
    
    def validate_structure(self, text):
        """Kiểm tra cấu trúc bài thi"""
        required_sections = ['Bài', 'Câu', 'Đáp án']
        # Logic kiểm tra...

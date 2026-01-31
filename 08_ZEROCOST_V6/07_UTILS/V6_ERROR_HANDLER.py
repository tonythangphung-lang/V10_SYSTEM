"""
FILE: V6_ERROR_HANDLER.py
MÔ TẢ: Xử lý lỗi thông minh
"""

class ErrorHandler:
    """XỬ LÝ LỖI THÔNG MINH"""
    
    def handle_error(self, error_type, context):
        """Xử lý lỗi dựa trên loại"""
        handlers = {
            'timeout': self._handle_timeout,
            'low_confidence': self._handle_low_confidence,
            'ai_error': self._handle_ai_error
        }
        return handlers.get(error_type, self._default_handler)(context)

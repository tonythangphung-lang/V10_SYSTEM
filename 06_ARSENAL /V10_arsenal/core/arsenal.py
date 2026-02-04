# Thêm vào arsenal.py hiện có
from ironskin_system import IronskinSystem

class GeminiArsenal:
    def __init__(self, problem_context=None):
        # ... các khởi tạo khác ...
        self.ironskin = IronskinSystem()
    
    def process_with_protection(self, image_path, text):
        """
        Xử lý với lớp bảo vệ IRONSKIN
        """
        # Kiểm tra và phục hồi ảnh xấu
        protected_text, correction_log = self.ironskin.shield.apply_shield(
            image_path, 
            text
        )
        
        # Phục hồi cấu trúc
        lines = protected_text.split('\n')
        recovered = self.ironskin.recovery.recover_structure(lines)
        
        # Áp dụng cách ly lỗi
        final_result = self.ironskin.containment.get_safe_result("main")
        
        return {
            "final_text": final_result,
            "recovery_report": recovered,
            "correction_log": correction_log
        }

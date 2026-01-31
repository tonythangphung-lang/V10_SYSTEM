"""
FILE: V6_STEP_ENFORCER.py
MÔ TẢ: Ép buộc hiển thị từng bước giải
"""

class StepEnforcer:
    """ÉP BUỘC 5 BƯỚC TƯ DUY"""
    
    STEP_TEMPLATES = [
        "Bước 1: Phân tích đề bài",
        "Bước 2: Xác định phương pháp giải",
        "Bước 3: Thực hiện tính toán",
        "Bước 4: Kiểm tra kết quả",
        "Bước 5: Kết luận"
    ]
    
    def enforce_steps(self, solution):
        """Thêm template nếu thiếu bước"""
        # Logic thêm bước...

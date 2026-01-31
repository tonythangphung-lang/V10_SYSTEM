"""
FILE: V6_STOPPING_ENGINE.py
MÔ TẢ: Engine quyết định khi nào dừng
"""

import time

class StoppingEngine:
    """ĐỘNG CƠ DỪNG THÔNG MINH"""
    
    def __init__(self):
        self.thresholds = {
            1: 0.99,  # Vòng 1: 99%
            2: 0.97,  # Vòng 2: 97%
            3: 0.95   # Vòng 3: 95%
        }
        
        self.max_cycles = 5
        self.max_time_per_problem = 30.0  # giây
        self.start_time = None
    
    def should_stop(self, result: dict) -> bool:
        """
        QUYẾT ĐỊNH CÓ DỪNG KHÔNG
        
        Args:
            result: Dict chứa confidence, level, complexity
            
        Returns:
            bool: True nên dừng, False tiếp tục
        """
        if self.start_time is None:
            self.start_time = time.time()
        
        current_time = time.time()
        elapsed = current_time - self.start_time
        
        # KIỂM TRA THỜI GIAN
        if elapsed > self.max_time_per_problem:
            print(f"⏰ QUÁ THỜI GIAN ({elapsed:.1f}s) -> DỪNG")
            return True
        
        # LẤY THÔNG TIN TỪ RESULT
        confidence = result.get('confidence', 0)
        level = result.get('level', 1)
        complexity = result.get('complexity', 1)
        
        # KIỂM TRA NGƯỠNG CONFIDENCE
        required_confidence = self.thresholds.get(level, 0.90)
        
        if confidence >= required_confidence:
            print(f"✅ ĐẠT NGƯỠNG TIN CẬY ({confidence:.2%} >= {required_confidence:.2%}) -> DỪNG")
            return True
        
        # KIỂM TRA ĐỘ PHỨC TẠP THẤP
        if complexity <= 2 and confidence >= 0.85:
            print(f"📊 BÀI ĐƠN GIẢN, CONFIDENCE ĐỦ ({confidence:.2%}) -> DỪNG")
            return True
        
        # KIỂM TRA CONSISTENCY (nếu có)
        consistency = result.get('consistency_score', 1.0)
        if consistency >= 0.95 and confidence >= 0.90:
            print(f"🔒 CONSISTENCY CAO ({consistency:.2%}) -> DỪNG")
            return True
        
        return False
    
    def reset_timer(self):
        """RESET BỘ ĐẾM THỜI GIAN"""
        self.start_time = time.time()
    
    def calculate_optimal_stopping_point(self, confidence_history: list) -> int:
        """
        TÍNH ĐIỂM DỪNG TỐI ƯU DỰA TRÊN LỊCH SỬ
        
        Args:
            confidence_history: Danh sách confidence qua các vòng
            
        Returns:
            int: Số vòng tối ưu để dừng
        """
        if not confidence_history:
            return 1
        
        # TÌM ĐIỂM CONFIDENCE HỘI TỤ
        for i in range(1, len(confidence_history)):
            improvement = confidence_history[i] - confidence_history[i-1]
            
            # NẾU CẢI THIỆN < 1% → DỪNG
            if improvement < 0.01:
                return i
        
        return min(len(confidence_history), self.max_cycles)
    
    def get_stopping_reason(self, result: dict) -> str:
        """TRẢ VỀ LÝ DO DỪNG"""
        confidence = result.get('confidence', 0)
        level = result.get('level', 1)
        required = self.thresholds.get(level, 0.90)
        
        if confidence >= required:
            return f"Đạt ngưỡng tin cậy ({confidence:.2%} >= {required:.2%})"
        
        current_time = time.time()
        if self.start_time and (current_time - self.start_time) > self.max_time_per_problem:
            return "Quá thời gian cho phép"
        
        return "Chưa đạt điều kiện dừng"

# Demo
if __name__ == "__main__":
    stopper = StoppingEngine()
    
    test_results = [
        {'confidence': 0.85, 'level': 1, 'complexity': 3},
        {'confidence': 0.92, 'level': 1, 'complexity': 3},
        {'confidence': 0.99, 'level': 1, 'complexity': 3},
        {'confidence': 0.88, 'level': 2, 'complexity': 5},
        {'confidence': 0.96, 'level': 2, 'complexity': 5},
        {'confidence': 0.91, 'level': 3, 'complexity': 8},
    ]
    
    print("=" * 60)
    print("DEMO STOPPING ENGINE")
    print("=" * 60)
    
    for i, result in enumerate(test_results, 1):
        print(f"\n🔍 Kiểm tra kết quả {i}:")
        print(f"   Confidence: {result['confidence']:.2%}")
        print(f"   Level: {result['level']}")
        print(f"   Complexity: {result['complexity']}/10")
        
        should_stop = stopper.should_stop(result)
        reason = stopper.get_stopping_reason(result)
        
        print(f"   Quyết định: {'DỪNG ✅' if should_stop else 'TIẾP TỤC 🔄'}")
        print(f"   Lý do: {reason}")
        
        stopper.reset_timer()
    
    # Test optimal stopping
    confidence_history = [0.7, 0.85, 0.88, 0.89, 0.895]
    optimal = stopper.calculate_optimal_stopping_point(confidence_history)
    print(f"\n🎯 Điểm dừng tối ưu cho history {confidence_history}: Vòng {optimal}")

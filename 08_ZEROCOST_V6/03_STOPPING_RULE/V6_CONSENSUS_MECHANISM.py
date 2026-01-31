"""
FILE: V6_CONSENSUS_MECHANISM.py
MÔ TẢ: Cơ chế đồng thuận giữa các AI
"""

class ConsensusMechanism:
    """CƠ CHẾ ĐỒNG THUẬN 3 LẦN"""
    
    def get_consensus(self, solutions):
        """Lấy đồng thuận từ nhiều giải pháp"""
        if len(solutions) >= 3:
            # Lấy giải pháp xuất hiện nhiều nhất
            return max(set(solutions), key=solutions.count)

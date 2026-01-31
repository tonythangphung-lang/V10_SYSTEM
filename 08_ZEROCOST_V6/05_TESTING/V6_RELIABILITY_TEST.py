"""
FILE: V6_RELIABILITY_TEST.py
MÔ TẢ: Test độ tin cậy 99%
"""

class ReliabilityTest:
    """TEST ĐỘ TIN CẬY 99%"""
    
    def test_99_reliability(self, system, n_tests=10000):
        """Test đạt 99% độ tin cậy"""
        successes = 0
        for i in range(n_tests):
            if self._test_single_case(system):
                successes += 1
        
        reliability = successes / n_tests
        return reliability >= 0.99, reliability

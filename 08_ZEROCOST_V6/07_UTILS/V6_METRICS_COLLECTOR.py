"""
FILE: V6_METRICS_COLLECTOR.py
MÔ TẢ: Thu thập metrics hệ thống
"""

class MetricsCollector:
    """THU THẬP METRICS"""
    
    METRICS = [
        'accuracy', 'precision', 'recall', 'f1_score',
        'avg_processing_time', 'cost_per_problem'
    ]
    
    def collect_all(self):
        """Thu thập tất cả metrics"""
        return {metric: self._collect(metric) for metric in self.METRICS}

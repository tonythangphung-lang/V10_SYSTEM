"""
FILE: V6_MONITORING_DASHBOARD.py
MÔ TẢ: Dashboard giám sát hệ thống
"""

class MonitoringDashboard:
    """DASHBOARD GIÁM SÁT THỜI GIAN THỰC"""
    
    def display_metrics(self):
        """Hiển thị metrics thời gian thực"""
        metrics = self.collector.collect_all()
        
        print("="*60)
        print("📊 V6 MONITORING DASHBOARD")
        print("="*60)
        
        for name, value in metrics.items():
            print(f"{name}: {value}")

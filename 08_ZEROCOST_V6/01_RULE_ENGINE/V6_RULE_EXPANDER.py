"""
FILE: V6_RULE_EXPANDER.py
MÔ TẢ: Mở rộng thêm 200 rule toán học
"""

class RuleExpander:
    """MỞ RỘNG RULE ENGINE LÊN 300+ RULE"""
    
    def add_geometry_rules(self):
        """Thêm rule hình học"""
        geometry_rules = {
            'pythagoras': {
                'pattern': r'tam giác vuông|cạnh huyền',
                'solver': self._solve_pythagoras
            }
        }

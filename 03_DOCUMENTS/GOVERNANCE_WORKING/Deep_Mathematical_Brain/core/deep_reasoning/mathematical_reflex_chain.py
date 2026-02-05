# core/deep_reasoning/mathematical_reflex_chain.py
"""
CLASS 1: MATHEMATICAL REFLEX CHAIN - CHUỖI PHẢN XẠ TOÁN HỌC
Tích lũy kinh nghiệm từ các đời Trí Tâm V1-V12
"""

import json
from typing import Dict, List, Tuple, Set, Any
from dataclasses import dataclass, field
from enum import Enum

class MathLineage(Enum):
    """DÒNG HỌ TOÁN HỌC VIỆT NAM"""
    DAI_SO = "Đại Số"
    HINH_HOC = "Hình Học"
    BAT_DANG_THUC = "Bất Đẳng Thức"
    SO_HOC = "Số Học"
    TO_HOP = "Tổ Hợp"
    THUC_TE = "Toán Thực Tế"

class MathematicalWrinkle(Enum):
    """CÁC NẾP NHĂN SUY LUẬN TRÊN NÃO TOÁN HỌC"""
    PREDICTION = "Dự đoán kịch bản"
    COMPLETENESS = "Kiểm tra đủ/thiếu"
    LOGIC_CHAIN = "Chuỗi logic chặt chẽ"
    PATTERN_RECOG = "Nhận diện mẫu nhanh"
    OPTIMIZATION = "Tối ưu đường đi"
    ERROR_FORECAST = "Dự báo lỗi"
    INSIGHT_SYNTHESIS = "Tổng hợp insight"

@dataclass
class ScenarioPrediction:
    """Một kịch bản dự đoán"""
    name: str
    trigger_patterns: List[str]
    probability: float
    solution_steps: List[str]
    completeness_checks: List[str]
    common_errors: List[str]
    elegant_variations: List[str]
    ancestor_solutions: List[str] = field(default_factory=list)

@dataclass  
class MathPattern:
    """Một mẫu toán học nhận diện được"""
    name: str
    lineage: MathLineage
    signature_phrases: List[str]
    structural_patterns: List[str]
    depth_level: int  # 1-3: Cơ bản, Trung bình, Nâng cao
    prediction_chains: List[ScenarioPrediction]
    completeness_checklist: Dict[str, List[str]]
    historical_cases: List[Dict] = field(default_factory=list)

class MathematicalReflexChain:
    """
    CHUỖI PHẢN XẠ TOÁN HỌC - NẾP NHĂN TÍCH LŨY
    
    Triết lý: Mỗi lần giải bài toán là một lần "rèn" nếp nhăn mới trên não
    """
    
    def __init__(self, experience_db_path: str = "knowledge/experience_database.json"):
        self.lineages = self._initialize_lineages()
        self.wrinkles = self._initialize_wrinkles()
        self.experience_db = self._load_experience_database(experience_db_path)
        
        # NẾP NHĂN TỰ HỌC - TỰ ĐỘNG CẬP NHẬT
        self.self_learning_engine = SelfLearningEngine()
        
    def _initialize_lineages(self) -> Dict[MathLineage, Dict]:
        """KHỞI TẠO 6 DÒNG HỌ TOÁN HỌC VIỆT NAM"""
        
        return {
            MathLineage.DAI_SO: {
                "ancestors": [
                    "Trí_Tâm_V1_Algebra_Core",
                    "Trí_Tâm_V3_Equation_Master", 
                    "Trí_Tâm_V5_System_Solver",
                    "Trí_Tâm_V7_Polynomial_Expert",
                    "Trí_Tâm_V9_ADN_Dai_So"
                ],
                "sub_lineages": {
                    "PHUONG_TRINH": ["Bậc nhất", "Bậc hai", "Chứa tham số", "Vô tỉ"],
                    "HE_PHUONG_TRINH": ["Đối xứng", "Đẳng cấp", "Chứa căn", "Không mẫu mực"],
                    "BAT_PHUONG_TRINH": ["Bậc nhất", "Bậc hai", "Chứa trị tuyệt đối"],
                    "HAM_SO": ["Đồ thị", "Tương giao", "Cực trị"]
                },
                "pattern_library": self._build_dai_so_pattern_library(),
                "reflex_arcs": self._build_dai_so_reflex_arcs()
            },
            
            MathLineage.HINH_HOC: {
                "ancestors": [
                    "Trí_Tâm_V2_Geometry_Basics",
                    "Trí_Tâm_V4_Triangle_Specialist",
                    "Trí_Tâm_V6_Circle_Master",
                    "Trí_Tâm_V8_Coordinate_Geometry",
                    "Trí_Tâm_V10_ADN_Hinh_Hoc"
                ],
                "sub_lineages": {
                    "TAM_GIAC": ["Đồng dạng", "Bằng nhau", "Đường đặc biệt", "Tỉ số"],
                    "TU_GIAC": ["Hình bình hành", "Hình thang", "Hình thoi", "Hình vuông"],
                    "DUONG_TRON": ["Tiếp tuyến", "Cung góc", "Đường kính", "Tiếp xúc"],
                    "GOC": ["Đối đỉnh", "So le", "Đồng vị", "Kề bù"]
                },
                "pattern_library": self._build_hinh_hoc_pattern_library(),
                "reflex_arcs": self._build_hinh_hoc_reflex_arcs()
            },
            
            MathLineage.BAT_DANG_THUC: {
                "ancestors": [
                    "Trí_Tâm_V3_Inequality_Starter",
                    "Trí_Tâm_V6_AMGM_Expert",
                    "Trí_Tâm_V9_Cauchy_Schwarz_Master",
                    "Trí_Tâm_V11_Jensen_Chebyshev",
                    "Trí_Tâm_V12_ADN_Bat_Dang_Thuc"
                ],
                "sub_lineages": {
                    "CO_SO": ["AM-GM", "Cauchy-Schwarz", "Bất đẳng thức cơ bản"],
                    "KI_THUAT": ["Đổi biến", "Sử dụng điểm rơi", "Chuẩn hóa"],
                    "UNG_DUNG": ["Tìm GTLN/GTNN", "Chứng minh bất đẳng thức"]
                },
                "pattern_library": self._build_bdt_pattern_library(),
                "reflex_arcs": self._build_bdt_reflex_arcs()
            }
        }
    
    def _initialize_wrinkles(self) -> Dict[MathematicalWrinkle, Dict]:
        """KHỞI TẠO 7 NẾP NHĂN SUY LUẬN CHÍNH"""
        
        return {
            MathematicalWrinkle.PREDICTION: {
                "description": "Dự đoán các kịch bản có thể xảy ra trước khi giải",
                "activation_triggers": ["thấy từ khóa", "phát hiện cấu trúc", "nhận pattern"],
                "method": "Phân tích sơ bộ → Liệt kê khả năng → Đánh giá xác suất",
                "output_format": "Danh sách kịch bản có xác suất",
                "strength_factor": 0.95,  # Độ tin cậy của nếp nhăn này
                "historical_success_rate": 0.88
            },
            
            MathematicalWrinkle.COMPLETENESS: {
                "description": "Tự động kiểm tra xem đã xét đủ trường hợp chưa",
                "activation_triggers": ["sau khi có lời giải", "khi review", "khi phát hiện lỗi"],
                "method": "Checklist theo dòng họ → Quét từng mục → Đánh dấu đủ/thiếu",
                "output_format": "Báo cáo độ đủ với các mục còn thiếu",
                "strength_factor": 0.92,
                "historical_success_rate": 0.91
            },
            
            MathematicalWrinkle.LOGIC_CHAIN: {
                "description": "Xây dựng và kiểm tra chuỗi logic không đứt gãy",
                "activation_triggers": ["khi đọc lời giải", "khi phân tích từng bước"],
                "method": "Map các bước → Kiểm tra kết nối → Phát hiện lỗ hổng",
                "output_format": "Sơ đồ logic với các điểm yếu được đánh dấu",
                "strength_factor": 0.90,
                "historical_success_rate": 0.89
            },
            
            MathematicalWrinkle.PATTERN_RECOG: {
                "description": "Nhận diện mẫu toán học trong 2-3 giây",
                "activation_triggers": ["đọc đề bài", "nhìn công thức", "phát hiện cấu trúc"],
                "method": "Quét từ khóa → So sánh với thư viện → Phân loại",
                "output_format": "Pattern đã nhận diện với độ tin cậy",
                "strength_factor": 0.96,
                "historical_success_rate": 0.94
            },
            
            MathematicalWrinkle.OPTIMIZATION: {
                "description": "Tìm đường đi tối ưu trong rừng phương án",
                "activation_triggers": ["có nhiều cách giải", "lời giải dài", "cần cải thiện"],
                "method": "Phân tích độ phức tạp → So sánh phương án → Chọn tối ưu",
                "output_format": "Đường đi tối ưu với lý do lựa chọn",
                "strength_factor": 0.88,
                "historical_success_rate": 0.85
            },
            
            MathematicalWrinkle.ERROR_FORECAST: {
                "description": "Dự báo lỗi học sinh thường mắc với pattern này",
                "activation_triggers": ["nhận diện pattern", "phát hiện học sinh yếu"],
                "method": "Tra cứu kinh nghiệm → Dự đoán lỗi → Đánh giá rủi ro",
                "output_format": "Danh sách lỗi dự báo với mức độ rủi ro",
                "strength_factor": 0.87,
                "historical_success_rate": 0.82
            },
            
            MathematicalWrinkle.INSIGHT_SYNTHESIS: {
                "description": "Tổng hợp insight sâu từ bài toán",
                "activation_triggers": ["sau khi giải xong", "khi review sâu"],
                "method": "Phân tích đa chiều → Trích xuất insight → Tổng hợp thành nguyên tắc",
                "output_format": "Các insight sâu với ứng dụng thực tế",
                "strength_factor": 0.85,
                "historical_success_rate": 0.80
            }
        }
    
    def _build_dai_so_pattern_library(self) -> List[MathPattern]:
        """XÂY DỰNG THƯ VIỆN MẪU ĐẠI SỐ"""
        
        return [
            MathPattern(
                name="HỆ_PHƯƠNG_TRÌNH_ĐỐI_XỨNG_LOẠI_1",
                lineage=MathLineage.DAI_SO,
                signature_phrases=[
                    "x + y", "xy", "x² + y²", "x³ + y³",
                    "tính đối xứng", "hoán vị x,y không đổi"
                ],
                structural_patterns=[
                    "f(x,y) = f(y,x)",
                    "hệ gồm 2 phương trình đối xứng",
                    "có thể đặt S = x+y, P = xy"
                ],
                depth_level=2,
                prediction_chains=[
                    ScenarioPrediction(
                        name="Giải bằng đặt S,P",
                        trigger_patterns=["x+y", "xy", "x²+y²"],
                        probability=0.95,
                        solution_steps=[
                            "Nhận diện hệ đối xứng loại 1",
                            "Đặt S = x + y, P = xy",
                            "Biểu diễn hệ theo S, P",
                            "Giải hệ phương trình với S, P",
                            "x, y là nghiệm của t² - St + P = 0",
                            "Kiểm tra điều kiện Δ = S² - 4P ≥ 0",
                            "Kết luận nghiệm (x,y)"
                        ],
                        completeness_checks=[
                            "✓ Đã kiểm tra điều kiện S² ≥ 4P?",
                            "✓ Đã xét trường hợp P âm/dương?",
                            "✓ Đã kiểm tra nghiệm nguyên (nếu cần)?",
                            "✓ Đã thử lại nghiệm vào hệ ban đầu?"
                        ],
                        common_errors=[
                            "Quên điều kiện S² ≥ 4P",
                            "Không kiểm tra nghiệm âm",
                            "Nhầm lẫn giữa đối xứng loại 1 và loại 2",
                            "Không đặt điều kiện cho S, P từ đầu"
                        ],
                        elegant_variations=[
                            "Dùng tính đối xứng để suy ra x=y",
                            "Sử dụng bất đẳng thức để tìm miền giá trị",
                            "Đánh giá trực tiếp không cần đặt ẩn phụ"
                        ]
                    )
                ],
                completeness_checklist={
                    "BẮT_BUỘC": [
                        "Kiểm tra tính đối xứng thực sự",
                        "Đặt điều kiện cho S và P (nếu cần)",
                        "Kiểm tra Δ của phương trình bậc 2",
                        "Đối chiếu nghiệm với điều kiện bài toán"
                    ],
                    "NÂNG_CAO": [
                        "Xét tính duy nhất nghiệm (nếu có)",
                        "Đánh giá miền giá trị của S, P",
                        "Tìm cách giải ngắn hơn",
                        "Khái quát hóa cho bài toán tổng quát"
                    ]
                }
            ),
            
            MathPattern(
                name="PHƯƠNG_TRÌNH_CHỨA_CĂN_THỨC",
                lineage=MathLineage.DAI_SO,
                signature_phrases=[
                    "√", "căn bậc hai", "căn thức", "trong căn",
                    "điều kiện xác định", "bình phương hai vế"
                ],
                structural_patterns=[
                    "√(f(x)) = g(x)",
                    "√(f(x)) + √(g(x)) = h(x)",
                    "√(f(x)) + √(g(x)) = √(h(x))"
                ],
                depth_level=3,
                prediction_chains=[
                    ScenarioPrediction(
                        name="Bình phương hai vế",
                        trigger_patterns=["√(...) = ...", "căn đơn độc"],
                        probability=0.85,
                        solution_steps=[
                            "Đặt điều kiện xác định: biểu thức trong căn ≥ 0",
                            "Điều kiện phụ: vế phải ≥ 0 (nếu cần)",
                            "Bình phương hai vế",
                            "Giải phương trình thu được",
                            "Kiểm tra nghiệm với điều kiện xác định",
                            "Loại nghiệm ngoại lai",
                            "Kết luận nghiệm"
                        ],
                        completeness_checks=[
                            "✓ Đã đặt đủ điều kiện xác định?",
                            "✓ Đã kiểm tra điều kiện sau bình phương?",
                            "✓ Đã thử lại tất cả nghiệm?",
                            "✓ Đã xét trường hợp đặc biệt?"
                        ],
                        common_errors=[
                            "Quên đặt điều kiện xác định",
                            "Không kiểm tra nghiệm ngoại lai sau bình phương",
                            "Bình phương khi hai vế chưa cùng dấu",
                            "Sai sót trong biến đổi đại số"
                        ],
                        elegant_variations=[
                            "Đặt ẩn phụ t = √(...)",
                            "Nhân liên hợp",
                            "Đánh giá bằng bất đẳng thức",
                            "Sử dụng tính đơn điệu của hàm số"
                        ]
                    ),
                    
                    ScenarioPrediction(
                        name="Đặt ẩn phụ",
                        trigger_patterns=["nhiều căn thức", "√(...) + √(...)"],
                        probability=0.70,
                        solution_steps=[
                            "Đặt ẩn phụ để giảm số căn thức",
                            "Tìm mối quan hệ giữa các ẩn phụ",
                            "Đưa về hệ phương trình",
                            "Giải hệ phương trình",
                            "Trả về biến ban đầu",
                            "Kiểm tra điều kiện",
                            "Kết luận nghiệm"
                        ],
                        completeness_checks=[
                            "✓ Đã chọn ẩn phụ tối ưu?",
                            "✓ Đã xét miền giá trị của ẩn phụ?",
                            "✓ Đã kiểm tra tính khả nghịch?",
                            "✓ Đã xét mọi khả năng của ẩn phụ?"
                        ],
                        common_errors=[
                            "Chọn ẩn phụ không tối ưu",
                            "Quên điều kiện của ẩn phụ",
                            "Không kiểm tra tính khả nghịch",
                            "Bỏ sót nghiệm khi trả biến"
                        ],
                        elegant_variations=[
                            "Đặt ẩn phụ lượng giác",
                            "Sử dụng bất đẳng thức để đánh giá",
                            "Kết hợp nhiều phương pháp",
                            "Giải bằng đồ thị"
                        ]
                    )
                ],
                completeness_checklist={
                    "BẮT_BUỘC": [
                        "Điều kiện xác định cho tất cả căn thức",
                        "Điều kiện để bình phương (nếu dùng)",
                        "Kiểm tra nghiệm sau khi giải",
                        "Loại bỏ nghiệm ngoại lai"
                    ],
                    "NÂNG_CAO": [
                        "Xét tính duy nhất nghiệm",
                        "Đánh giá miền giá trị trước khi giải",
                        "Tìm cách giải không cần bình phương",
                        "Khái quát hóa phương pháp"
                    ]
                }
            )
        ]
    
    def _build_hinh_hoc_pattern_library(self) -> List[MathPattern]:
        """XÂY DỰNG THƯ VIỆN MẪU HÌNH HỌC"""
        
        return [
            MathPattern(
                name="CHỨNG_MINH_HAI_TAM_GIÁC_ĐỒNG_DẠNG",
                lineage=MathLineage.HINH_HOC,
                signature_phrases=[
                    "chứng minh đồng dạng", "tam giác", "góc bằng nhau",
                    "tỉ lệ cạnh", "góc-góc", "cạnh-cạnh-cạnh"
                ],
                structural_patterns=[
                    "ΔABC ∼ ΔXYZ",
                    "cần chứng minh các góc tương ứng bằng nhau",
                    "hoặc các cạnh tương ứng tỉ lệ"
                ],
                depth_level=2,
                prediction_chains=[
                    ScenarioPrediction(
                        name="Chứng minh theo trường hợp góc-góc",
                        trigger_patterns=["góc bằng nhau", "có góc chung"],
                        probability=0.90,
                        solution_steps=[
                            "Vẽ hình chính xác với đầy đủ ký hiệu",
                            "Xác định các cặp góc bằng nhau có sẵn",
                            "Tìm hoặc chứng minh thêm một cặp góc bằng nhau",
                            "Kết luận hai tam giác đồng dạng (g-g)",
                            "Suy ra các cặp cạnh tương ứng tỉ lệ (nếu cần)",
                            "Áp dụng tỉ số đồng dạng để giải tiếp"
                        ],
                        completeness_checks=[
                            "✓ Đã vẽ hình đúng với giả thiết?",
                            "✓ Đã ghi đủ ký hiệu góc, cạnh?",
                            "✓ Đã chứng minh đủ 2 cặp góc bằng nhau?",
                            "✓ Đã sắp xếp đỉnh tương ứng đúng?"
                        ],
                        common_errors=[
                            "Vẽ hình sai vị trí",
                            "Nhầm lẫn đỉnh tương ứng",
                            "Thiếu một cặp góc để kết luận",
                            "Không ghi rõ trường hợp đồng dạng"
                        ],
                        elegant_variations=[
                            "Sử dụng tính chất góc nội tiếp",
                            "Dùng đường song song tạo góc đồng vị",
                            "Kết hợp nhiều cặp tam giác đồng dạng",
                            "Dùng định lý Menelaus, Ceva"
                        ]
                    )
                ],
                completeness_checklist={
                    "BẮT_BUỘC": [
                        "Hình vẽ chính xác với giả thiết",
                        "Ký hiệu rõ ràng các điểm, góc, cạnh",
                        "Chứng minh đủ điều kiện đồng dạng",
                        "Ghi rõ trường hợp đồng dạng"
                    ],
                    "NÂNG_CAO": [
                        "Xét tính duy nhất của cách chứng minh",
                        "Tìm nhiều cách chứng minh khác nhau",
                        "Khái quát hóa cho trường hợp tổng quát",
                        "Liên hệ với các định lý khác"
                    ]
                }
            )
        ]
    
    def _build_bdt_pattern_library(self) -> List[MathPattern]:
        """XÂY DỰNG THƯ VIỆN MẪU BẤT ĐẲNG THỨC"""
        
        return [
            MathPattern(
                name="CHỨNG_MINH_BẤT_ĐẲNG_THỨC_BẰNG_AM_GM",
                lineage=MathLineage.BAT_DANG_THUC,
                signature_phrases=[
                    "chứng minh", "≥", "≤", "AM-GM",
                    "trung bình cộng", "trung bình nhân",
                    "dấu bằng xảy ra khi"
                ],
                structural_patterns=[
                    "a + b ≥ 2√(ab)",
                    "(x+y)(1/x + 1/y) ≥ 4",
                    "tổng các phân thức ≥ k"
                ],
                depth_level=3,
                prediction_chains=[
                    ScenarioPrediction(
                        name="Áp dụng trực tiếp AM-GM",
                        trigger_patterns=["tích không đổi", "tổng không đổi", "các số dương"],
                        probability=0.85,
                        solution_steps=[
                            "Xác định các biến dương (điều kiện)",
                            "Tìm điểm rơi (khi nào dấu = xảy ra)",
                            "Áp dụng AM-GM cho các cặp/thích hợp",
                            "Biến đổi đại số để đưa về vế cần chứng minh",
                            "Kiểm tra điều kiện dấu bằng",
                            "Kết luận bất đẳng thức đúng"
                        ],
                        completeness_checks=[
                            "✓ Đã kiểm tra điều kiện các biến dương?",
                            "✓ Đã xác định đúng điểm rơi?",
                            "✓ Đã áp dụng AM-GM đúng chỗ?",
                            "✓ Đã kiểm tra dấu bằng xảy ra khi nào?"
                        ],
                        common_errors=[
                            "Áp dụng AM-GM khi biến chưa dương",
                            "Không tìm điểm rơi dẫn đến chứng minh sai",
                            "Áp dụng quá nhiều lần làm yếu bất đẳng thức",
                            "Không kiểm tra điều kiện dấu bằng"
                        ],
                        elegant_variations=[
                            "Sử dụng AM-GM ngược dấu",
                            "Kết hợp với Cauchy-Schwarz",
                            "Đổi biến để làm xuất hiện AM-GM",
                            "Sử dụng bất đẳng thức phụ"
                        ]
                    )
                ],
                completeness_checklist={
                    "BẮT_BUỘC": [
                        "Điều kiện các biến dương",
                        "Xác định điểm rơi",
                        "Kiểm tra dấu bằng có đạt được không",
                        "Đảm bảo biến đổi tương đương"
                    ],
                    "NÂNG_CAO": [
                        "Tìm cách chứng minh ngắn nhất",
                        "Khái quát hóa bất đẳng thức",
                        "Đánh giá độ chặt của bất đẳng thức",
                        "Tìm ứng dụng thực tế"
                    ]
                }
            )
        ]
    
    def _build_dai_so_reflex_arcs(self) -> Dict[str, List[str]]:
        """CUNG PHẢN XẠ ĐẠI SỐ - LIÊN KẾT TỰ ĐỘNG"""
        
        return {
            "THẤY_√": [
                "→ Nghĩ đến điều kiện xác định",
                "→ Nghĩ đến bình phương hai vế",
                "→ Nghĩ đến đặt ẩn phụ t = √(...)",
                "→ Nghĩ đến nhân liên hợp",
                "→ Dự báo lỗi: quên ĐKXĐ, nghiệm ngoại lai"
            ],
            
            "THẤY_HỆ_PHƯƠNG_TRÌNH": [
                "→ Phân loại: đối xứng, đẳng cấp, chứa căn?",
                "→ Nếu đối xứng: nghĩ đến đặt S, P",
                "→ Nếu đẳng cấp: nghĩ đến đặt y = kx",
                "→ Nếu chứa căn: nghĩ đến đặt ẩn phụ",
                "→ Dự báo lỗi: quên điều kiện, sót nghiệm"
            ],
            
            "THẤY_THAM_SỐ_m": [
                "→ Nghĩ đến biện luận theo m",
                "→ Tìm điều kiện của m để bài toán có nghĩa",
                "→ Xét các trường hợp đặc biệt của m",
                "→ Dự báo lỗi: thiếu trường hợp, biện luận không đủ"
            ]
        }
    
    def _build_hinh_hoc_reflex_arcs(self) -> Dict[str, List[str]]:
        """CUNG PHẢN XẠ HÌNH HỌC"""
        
        return {
            "THẤY_TAM_GIÁC_VUÔNG": [
                "→ Nghĩ đến định lý Pythagore",
                "→ Nghĩ đến hệ thức lượng trong tam giác vuông",
                "→ Nghĩ đến đường trung tuyến ứng với cạnh huyền",
                "→ Nghĩ đến tỉ số lượng giác",
                "→ Dự báo lỗi: nhầm cạnh huyền, sai hệ thức"
            ],
            
            "THẤY_ĐƯỜNG_TRÒN": [
                "→ Nghĩ đến góc nội tiếp, góc ở tâm",
                "→ Nghĩ đến tiếp tuyến, dây cung",
                "→ Nghĩ đến đường kính vuông góc dây cung",
                "→ Nghĩ đến tứ giác nội tiếp",
                "→ Dự báo lỗi: nhầm loại góc, sai tính chất"
            ]
        }
    
    def _build_bdt_reflex_arcs(self) -> Dict[str, List[str]]:
        """CUNG PHẢN XẠ BẤT ĐẲNG THỨC"""
        
        return {
            "THẤY_CÁC_SỐ_DƯƠNG": [
                "→ Nghĩ đến AM-GM",
                "→ Nghĩ đến Cauchy-Schwarz",
                "→ Nghĩ đến Bunhiacopxki",
                "→ Tìm điểm rơi",
                "→ Dự báo lỗi: áp dụng sai điều kiện, không tìm điểm rơi"
            ],
            
            "THẤY_TỔNG_CÁC_PHÂN_THỨC": [
                "→ Nghĩ đến Cauchy-Schwarz dạng Engel",
                "→ Nghĩ đến đổi biến để đơn giản hóa",
                "→ Nghĩ đến sử dụng bất đẳng thức phụ",
                "→ Dự báo lỗi: áp dụng trực tiếp không được"
            ]
        }
    
    def _load_experience_database(self, path: str) -> Dict:
        """TẢI CƠ SỞ DỮ LIỆU KINH NGHIỆM"""
        
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # Tạo database mẫu nếu chưa có
            return self._create_sample_experience_db()
    
    def _create_sample_experience_db(self) -> Dict:
        """TẠO CƠ SỞ DỮ LIỆU KINH NGHIỆM MẪU"""
        
        return {
            "case_studies": {
                "CASE_001": {
                    "problem_id": "HS_2024_001",
                    "problem_type": "HỆ_PHƯƠNG_TRÌNH_ĐỐI_XỨNG",
                    "student_solution": "Đặt S=x+y, P=xy nhưng quên ĐK S²≥4P",
                    "error_detected": "Quên điều kiện nghiệm thực",
                    "correction": "Bổ sung: ĐK S²≥4P, kiểm tra Δ≥0",
                    "learning_point": "Luôn kiểm tra điều kiện có nghiệm thực khi đặt S,P",
                    "ancestor_reference": "Trí_Tâm_V7: Bài 45, trang 123"
                },
                
                "CASE_002": {
                    "problem_id": "HS_2024_015",
                    "problem_type": "PHƯƠNG_TRÌNH_CHỨA_CĂN",
                    "student_solution": "Bình phương ngay mà quên ĐKXĐ",
                    "error_detected": "Nghiệm ngoại lai không được kiểm tra",
                    "correction": "Thêm bước đặt ĐKXĐ trước, kiểm tra nghiệm sau",
                    "learning_point": "Luôn đặt ĐKXĐ trước khi bình phương phương trình chứa căn",
                    "ancestor_reference": "Trí_Tâm_V5: Bài 23, trang 89"
                }
            },
            
            "elegant_solutions": {
                "ELEGANT_001": {
                    "problem": "Cho x,y>0, x+y=1. Tìm min của P=1/x + 1/y",
                    "standard_solution": "AM-GM: P = (x+y)(1/x+1/y) ≥ 4",
                    "elegant_solution": "Nhận xét: P = (x+y)/x + (x+y)/y = 2 + y/x + x/y ≥ 4",
                    "insight": "Đôi khi không cần AM-GM, chỉ cần biến đổi khéo",
                    "pattern_applicable": "BẤT_ĐẲNG_THỨC_TỔNG_PHÂN_THỨC"
                }
            },
            
            "prediction_rules": {
                "RULE_001": "Nếu bài có √(ax+b) và √(cx+d) → nghĩ đến đặt ẩn phụ hoặc bình phương",
                "RULE_002": "Nếu hệ phương trình đối xứng → đặt S=x+y, P=xy trong 90% trường hợp",
                "RULE_003": "Nếu bài hình có 'trung điểm' + 'song song' → nghĩ đến đường trung bình",
                "RULE_004": "Nếu bất đẳng thức có tổng phân thức → nghĩ đến Cauchy-Schwarz dạng Engel",
                "RULE_005": "Nếu phương trình bậc 2 có tham số m → luôn xét Δ và định lý Vi-ét"
            }
        }
    
    def activate_wrinkle(self, wrinkle_type: MathematicalWrinkle, 
                        context: Dict) -> Dict:
        """
        KÍCH HOẠT MỘT NẾP NHĂN SUY LUẬN
        
        Args:
            wrinkle_type: Loại nếp nhăn cần kích hoạt
            context: Ngữ cảnh bài toán
            
        Returns:
            Kết quả phân tích từ nếp nhăn đó
        """
        
        wrinkle_config = self.wrinkles.get(wrinkle_type)
        if not wrinkle_config:
            return {"error": f"Nếp nhăn {wrinkle_type} không tồn tại"}
        
        # Kiểm tra trigger có khớp không
        triggers = wrinkle_config["activation_triggers"]
        should_activate = any(
            self._check_trigger(trigger, context) 
            for trigger in triggers
        )
        
        if not should_activate:
            return {"status": "NOT_ACTIVATED", "reason": "Trigger không khớp"}
        
        # Thực hiện phân tích theo nếp nhăn
        analysis_method = getattr(self, f"_apply_{wrinkle_type.name.lower()}_wrinkle")
        result = analysis_method(context)
        
        # Ghi lại kinh nghiệm
        self.self_learning_engine.record_experience(
            wrinkle_type=wrinkle_type,
            context=context,
            result=result,
            success_metric=self._calculate_success_metric(result)
        )
        
        return {
            "status": "ACTIVATED",
            "wrinkle_type": wrinkle_type.value,
            "strength_factor": wrinkle_config["strength_factor"],
            "analysis_result": result,
            "confidence_score": self._calculate_confidence(result, wrinkle_config)
        }
    
    def _apply_prediction_wrinkle(self, context: Dict) -> Dict:
        """ÁP DỤNG NẾP NHĂN DỰ ĐOÁN"""
        
        problem_text = context.get("problem_text", "")
        detected_patterns = context.get("detected_patterns", [])
        
        predictions = []
        
        # Dự đoán cho từng pattern
        for pattern in detected_patterns:
            pattern_name = pattern.get("name")
            pattern_obj = self._find_pattern(pattern_name)
            
            if pattern_obj:
                for scenario in pattern_obj.prediction_chains:
                    # Tính xác suất scenario này xảy ra
                    probability = self._calculate_scenario_probability(
                        scenario, problem_text, pattern_obj
                    )
                    
                    if probability > 0.3:  # Ngưỡng tối thiểu
                        predictions.append({
                            "scenario": scenario.name,
                            "pattern": pattern_name,
                            "probability": probability,
                            "solution_steps": scenario.solution_steps,
                            "common_errors_to_watch": scenario.common_errors,
                            "elegant_variations": scenario.elegant_variations
                        })
        
        # Sắp xếp theo xác suất giảm dần
        predictions.sort(key=lambda x: x["probability"], reverse=True)
        
        return {
            "total_predictions": len(predictions),
            "top_prediction": predictions[0] if predictions else None,
            "all_predictions": predictions,
            "prediction_quality": self._assess_prediction_quality(predictions)
        }
    
    def _apply_completeness_wrinkle(self, context: Dict) -> Dict:
        """ÁP DỤNG NẾP NHĂN KIỂM TRA ĐỘ ĐỦ"""
        
        solution_text = context.get("solution_text", "")
        pattern_name = context.get("pattern_name", "")
        
        pattern_obj = self._find_pattern(pattern_name)
        if not pattern_obj:
            return {"error": f"Không tìm thấy pattern {pattern_name}"}
        
        checklist = pattern_obj.completeness_checklist
        audit_results = {
            "BẮT_BUỘC": [],
            "NÂNG_CAO": [],
            "missing_items": [],
            "completeness_score": 0
        }
        
        # Kiểm tra các mục bắt buộc
        for item in checklist.get("BẮT_BUỘC", []):
            if self._check_item_in_solution(item, solution_text):
                audit_results["BẮT_BUỘC"].append({
                    "item": item,
                    "status": "PASS",
                    "evidence": self._find_evidence(item, solution_text)
                })
            else:
                audit_results["BẮT_BUỘC"].append({
                    "item": item,
                    "status": "FAIL",
                    "recommendation": f"Cần bổ sung: {item}"
                })
                audit_results["missing_items"].append(item)
        
        # Kiểm tra các mục nâng cao
        for item in checklist.get("NÂNG_CAO", []):
            if self._check_item_in_solution(item, solution_text):
                audit_results["NÂNG_CAO"].append({
                    "item": item,
                    "status": "PASS",
                    "evidence": self._find_evidence(item, solution_text)
                })
            else:
                audit_results["NÂNG_CAO"].append({
                    "item": item,
                    "status": "FAIL",
                    "recommendation": f"Có thể cải thiện: {item}"
                })
        
        # Tính điểm độ đủ
        total_required = len(checklist.get("BẮT_BUỘC", []))
        passed_required = sum(1 for item in audit_results["BẮT_BUỘC"] 
                            if item["status"] == "PASS")
        
        if total_required > 0:
            completeness_score = (passed_required / total_required) * 100
        else:
            completeness_score = 100
        
        audit_results["completeness_score"] = completeness_score
        
        return audit_results
    
    def _apply_logic_chain_wrinkle(self, context: Dict) -> Dict:
        """ÁP DỤNG NẾP NHĂN CHUỖI LOGIC"""
        
        solution_text = context.get("solution_text", "")
        steps = self._extract_solution_steps(solution_text)
        
        logical_analysis = {
            "total_steps": len(steps),
            "step_connections": [],
            "logical_gaps": [],
            "chain_strength": 0
        }
        
        # Phân tích kết nối giữa các bước
        for i in range(len(steps) - 1):
            current_step = steps[i]
            next_step = steps[i + 1]
            
            connection_strength = self._analyze_logical_connection(
                current_step, next_step
            )
            
            logical_analysis["step_connections"].append({
                "from_step": i + 1,
                "to_step": i + 2,
                "connection_strength": connection_strength,
                "connection_type": self._identify_connection_type(current_step, next_step)
            })
            
            # Phát hiện lỗ hổng logic
            if connection_strength < 0.5:
                logical_analysis["logical_gaps"].append({
                    "between_steps": f"{i+1} → {i+2}",
                    "gap_description": "Thiếu lập luận nối giữa hai bước",
                    "suggestion": self._suggest_bridge(current_step, next_step)
                })
        
        # Tính độ mạnh của chuỗi logic
        if len(steps) > 1:
            avg_connection = sum(
                conn["connection_strength"] 
                for conn in logical_analysis["step_connections"]
            ) / len(logical_analysis["step_connections"])
            
            logical_analysis["chain_strength"] = avg_connection * 100
        
        return logical_analysis
    
    def _apply_pattern_recognition_wrinkle(self, context: Dict) -> Dict:
        """ÁP DỤNG NẾP NHĂN NHẬN DIỆN MẪU"""
        
        problem_text = context.get("problem_text", "")
        
        recognized_patterns = []
        
        # Quét qua tất cả các pattern trong thư viện
        for lineage in self.lineages.values():
            for pattern in lineage.get("pattern_library", []):
                match_score = self._calculate_pattern_match_score(
                    pattern, problem_text
                )
                
                if match_score > 0.6:  # Ngưỡng nhận diện
                    recognized_patterns.append({
                        "pattern_name": pattern.name,
                        "lineage": pattern.lineage.value,
                        "match_score": match_score,
                        "signatures_found": self._find_signatures(pattern, problem_text),
                        "depth_level": pattern.depth_level,
                        "prediction_chains_available": len(pattern.prediction_chains)
                    })
        
        # Sắp xếp theo độ khớp
        recognized_patterns.sort(key=lambda x: x["match_score"], reverse=True)
        
        return {
            "total_patterns_found": len(recognized_patterns),
            "primary_pattern": recognized_patterns[0] if recognized_patterns else None,
            "all_patterns": recognized_patterns,
            "recognition_confidence": self._calculate_recognition_confidence(recognized_patterns)
        }
    
    # ========== PHƯƠNG THỨC TIỆN ÍCH ==========
    
    def _find_pattern(self, pattern_name: str) -> MathPattern:
        """TÌM PATTERN THEO TÊN"""
        
        for lineage in self.lineages.values():
            for pattern in lineage.get("pattern_library", []):
                if pattern.name == pattern_name:
                    return pattern
        return None
    
    def _calculate_scenario_probability(self, scenario: ScenarioPrediction, 
                                      problem_text: str, 
                                      pattern: MathPattern) -> float:
        """TÍNH XÁC SUẤT KỊCH BẢN"""
        
        base_probability = scenario.probability
        
        # Tăng xác suất nếu trigger patterns xuất hiện nhiều
        trigger_hits = 0
        for trigger in scenario.trigger_patterns:
            if trigger.lower() in problem_text.lower():
                trigger_hits += 1
        
        trigger_boost = min(trigger_hits * 0.1, 0.3)
        
        # Giảm xác suất nếu pattern depth không phù hợp
        depth_penalty = 0
        if pattern.depth_level == 3 and "lớp 9" not in problem_text:
            depth_penalty = 0.2
        
        final_probability = base_probability + trigger_boost - depth_penalty
        return max(0.1, min(1.0, final_probability))
    
    def _check_item_in_solution(self, checklist_item: str, solution_text: str) -> bool:
        """KIỂM TRA XEM CHECKLIST ITEM CÓ TRONG LỜI GIẢI KHÔNG"""
        
        # Chuyển checklist item thành các từ khóa tìm kiếm
        keywords = self._extract_keywords_from_item(checklist_item)
        
        solution_lower = solution_text.lower()
        
        # Kiểm tra xem có đủ từ khóa không
        found_keywords = sum(1 for kw in keywords if kw in solution_lower)
        
        return found_keywords >= len(keywords) * 0.7  # 70% keywords xuất hiện
    
    def _analyze_logical_connection(self, step1: str, step2: str) -> float:
        """PHÂN TÍCH ĐỘ MẠNH KẾT NỐI GIỮA 2 BƯỚC"""
        
        # Các từ nối logic mạnh
        strong_connectors = ["vì", "do", "nên", "suy ra", "⇒", "→", "do đó", "từ đó", "vậy"]
        
        # Các từ nối logic yếu
        weak_connectors = ["và", "rồi", "sau đó", "tiếp theo"]
        
        step1_lower = step1.lower()
        step2_lower = step2.lower()
        
        connection_score = 0.0
        
        # Kiểm tra từ nối logic
        for connector in strong_connectors:
            if connector in step1_lower or connector in step2_lower:
                connection_score += 0.3
        
        for connector in weak_connectors:
            if connector in step1_lower or connector in step2_lower:
                connection_score += 0.1
        
        # Kiểm tra tính kế thừa biến số
        variables_step1 = self._extract_variables(step1)
        variables_step2 = self._extract_variables(step2)
        
        common_variables = set(variables_step1) & set(variables_step2)
        if common_variables:
            connection_score += 0.4
        
        # Giới hạn điểm số từ 0-1
        return min(1.0, connection_score)
    
    def _calculate_pattern_match_score(self, pattern: MathPattern, 
                                     problem_text: str) -> float:
        """TÍNH ĐIỂM KHỚP VỚI PATTERN"""
        
        problem_lower = problem_text.lower()
        match_score = 0.0
        
        # Kiểm tra signature phrases
        for phrase in pattern.signature_phrases:
            if phrase.lower() in problem_lower:
                match_score += 0.2
        
        # Kiểm tra structural patterns
        for struct_pattern in pattern.structural_patterns:
            # Đơn giản hóa: kiểm tra từ khóa trong pattern
            keywords = struct_pattern.lower().split()
            found_keywords = sum(1 for kw in keywords 
                               if kw in problem_lower and len(kw) > 2)
            
            if found_keywords >= len(keywords) * 0.5:
                match_score += 0.3
        
        # Giới hạn điểm số
        return min(1.0, match_score)
    
    def _extract_solution_steps(self, solution_text: str) -> List[str]:
        """TRÍCH XUẤT CÁC BƯỚC TỪ LỜI GIẢI"""
        
        # Phân tách theo các dấu hiệu bước
        step_delimiters = [
            "bước", "bước 1", "bước 2", "bước 3", "bước 4", "bước 5",
            "đầu tiên", "tiếp theo", "sau đó", "cuối cùng",
            "1)", "2)", "3)", "4)", "5)",
            "•", "✓", "→"
        ]
        
        steps = []
        current_step = ""
        
        lines = solution_text.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Kiểm tra xem có phải bắt đầu bước mới không
            is_new_step = any(
                line.lower().startswith(delimiter) 
                for delimiter in step_delimiters
            )
            
            if is_new_step and current_step:
                steps.append(current_step)
                current_step = line
            else:
                if current_step:
                    current_step += " " + line
                else:
                    current_step = line
        
        # Thêm bước cuối cùng
        if current_step:
            steps.append(current_step)
        
        return steps
    
    def _extract_variables(self, text: str) -> List[str]:
        """TRÍCH XUẤT BIẾN SỐ TỪ VĂN BẢN"""
        
        import re
        # Tìm các chữ cái đơn lẻ (thường là biến)
        variables = re.findall(r'\b[a-zA-Z]\b', text)
        
        # Lọc bỏ các từ thông dụng
        common_words = ['và', 'có', 'là', 'để', 'từ', 'theo', 'ta']
        variables = [v for v in variables 
                    if v.lower() not in common_words and v.isalpha()]
        
        return list(set(variables))  # Loại bỏ trùng lặp


class SelfLearningEngine:
    """
    ĐỘNG CƠ TỰ HỌC - TỰ ĐỘNG CẬP NHẬT NẾP NHĂN
    
    Mỗi khi chấm bài, học thêm từ lỗi học sinh
    Mỗi khi thấy cách giải hay, ghi nhớ vào kinh nghiệm
    """
    
    def __init__(self, learning_rate: float = 0.1):
        self.learning_rate = learning_rate
        self.experience_buffer = []
        self.learned_patterns = {}
        
    def record_experience(self, wrinkle_type: MathematicalWrinkle,
                         context: Dict, result: Dict,
                         success_metric: float):
        """
        GHI LẠI KINH NGHIỆM TỪ MỘT LẦN PHÂN TÍCH
        
        success_metric: 0-1, đánh giá độ thành công
        """
        
        experience = {
            "timestamp": self._get_timestamp(),
            "wrinkle_type": wrinkle_type.name,
            "context_summary": self._summarize_context(context),
            "result_summary": self._summarize_result(result),
            "success_metric": success_metric,
            "learned_lesson": self._extract_lesson(context, result, success_metric)
        }
        
        self.experience_buffer.append(experience)
        
        # Nếu đủ 10 kinh nghiệm, tổng hợp học
        if len(self.experience_buffer) >= 10:
            self._consolidate_learning()
    
    def _consolidate_learning(self):
        """TỔNG HỢP HỌC TẬP TỪ KINH NGHIỆM"""
        
        # Phân nhóm theo wrinkle type
        experiences_by_wrinkle = {}
        for exp in self.experience_buffer:
            wrinkle = exp["wrinkle_type"]
            if wrinkle not in experiences_by_wrinkle:
                experiences_by_wrinkle[wrinkle] = []
            experiences_by_wrinkle[wrinkle].append(exp)
        
        # Cập nhật strength factor cho mỗi wrinkle
        for wrinkle, exps in experiences_by_wrinkle.items():
            avg_success = sum(e["success_metric"] for e in exps) / len(exps)
            
            # Ghi lại pattern học được
            for exp in exps:
                lesson = exp.get("learned_lesson")
                if lesson:
                    pattern_key = f"{wrinkle}_{hash(lesson) % 1000:04d}"
                    self.learned_patterns[pattern_key] = {
                        "wrinkle": wrinkle,
                        "lesson": lesson,
                        "success_rate": avg_success,
                        "first_seen": exp["timestamp"],
                        "usage_count": 1
                    }
        
        # Xóa buffer cũ
        self.experience_buffer = []
    
    def _extract_lesson(self, context: Dict, result: Dict, 
                       success_metric: float) -> str:
        """TRÍCH XUẤT BÀI HỌC TỪ KINH NGHIỆM"""
        
        if success_metric > 0.8:
            # Phân tích thành công - học cái hay
            if "prediction" in result:
                return f"Dự đoán chính xác khi thấy: {context.get('trigger', '')}"
            elif "completeness" in result:
                return f"Checklist hiệu quả cho: {context.get('pattern_name', '')}"
        else:
            # Phân tích chưa tốt - học cái cần cải thiện
            return f"Cần cải thiện {context.get('wrinkle_type', '')} khi gặp: {context.get('problem_type', '')}"
        
        return "Kinh nghiệm chung"
    
    def _summarize_context(self, context: Dict) -> str:
        """TÓM TẮT NGỮ CẢNH"""
        
        # Giới hạn độ dài
        import json
        context_str = json.dumps(context, ensure_ascii=False)
        return context_str[:200] + "..." if len(context_str) > 200 else context_str
    
    def _summarize_result(self, result: Dict) -> str:
        """TÓM TẮT KẾT QUẢ"""
        
        if "error" in result:
            return f"Lỗi: {result['error']}"
        
        key_points = []
        for key in ["total_predictions", "completeness_score", "chain_strength"]:
            if key in result:
                key_points.append(f"{key}: {result[key]}")
        
        return ", ".join(key_points)
    
    def _get_timestamp(self) -> str:
        """LẤY THỜI GIAN HIỆN TẠI"""
        
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

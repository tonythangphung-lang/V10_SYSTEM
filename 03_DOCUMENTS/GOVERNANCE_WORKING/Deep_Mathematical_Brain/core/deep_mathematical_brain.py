# core/deep_mathematical_brain.py
"""
TRÍ TÂM V12 DEEP REASONING ENGINE
Bộ não toán học với nếp nhăn suy luận sâu
"""

class MathematicalReflexChain:
    """CHUỖI PHẢN XẠ TOÁN HỌC - NHƯ NẾP NHĂN TRÊN NÃO"""
    
    def __init__(self):
        # CÁC DÒNG HỌ TOÁN HỌC VIỆT NAM - ĐÃ TÍCH LŨY QUA NHIỀU ĐỜI
        self.math_lineages = {
            # Dòng họ Đại Số
            "DAI_SO_LINEAGE": {
                "ancestors": ["V1_Algebra", "V2_Equations", "V3_Systems", "V4_ADN"],
                "pattern_recognition": self._dai_so_patterns(),
                "prediction_chains": self._dai_so_prediction_chains(),
                "completeness_checks": self._dai_so_completeness_checks()
            },
            
            # Dòng họ Hình Học
            "HINH_HOC_LINEAGE": {
                "ancestors": ["V5_Geometry", "V6_Triangle", "V7_Circle", "V8_ADN"],
                "pattern_recognition": self._hinh_hoc_patterns(),
                "prediction_chains": self._hinh_hoc_prediction_chains(),
                "completeness_checks": self._hinh_hoc_completeness_checks()
            },
            
            # Dòng họ Bất Đẳng Thức
            "BAT_DANG_THUC_LINEAGE": {
                "ancestors": ["V9_Inequality", "V10_AMGM", "V11_Cauchy", "V12_ADN"],
                "pattern_recognition": self._bdt_patterns(),
                "prediction_chains": self._bdt_prediction_chains(),
                "completeness_checks": self._bdt_completeness_checks()
            }
        }
        
        # NẾP NHĂN SUY LUẬN - ĐƯỢC "RÈN" QUA NHIỀU BÀI TOÁN
        self.mathematical_wrinkles = self._build_mathematical_wrinkles()
    
    def _build_mathematical_wrinkles(self):
        """
        XÂY DỰNG NẾP NHĂN SUY LUẬN - TỔNG HỢP KINH NGHIỆM TỪ CÁC ĐỜI TRÍ TÂM
        """
        return {
            # Nếp nhăn 1: DỰ ĐOÁN KỊCH BẢN TRƯỚC KHI GIẢI
            "PREDICTION_WRINKLE": {
                "purpose": "Dự đoán các trường hợp có thể xảy ra",
                "method": "Phân tích cấu trúc → Liệt kê khả năng → Ưu tiên",
                "example": "Phương trình chứa căn → Dự đoán: (1) Bình phương, (2) Đặt ẩn phụ, (3) Đánh giá"
            },
            
            # Nếp nhăn 2: KIỂM TRA ĐỦ/THIẾU
            "COMPLETENESS_WRINKLE": {
                "purpose": "Phát hiện sót trường hợp, điều kiện",
                "method": "Checklist tự động cho từng dạng",
                "example": "Hệ phương trình → Kiểm tra: (✓) ĐKXĐ, (✓) Đối xứng?, (✓) Nghiệm âm/dương?"
            },
            
            # Nếp nhăn 3: CHUỖI LOGIC CHẶT CHẼ
            "LOGIC_CHAIN_WRINKLE": {
                "purpose": "Xâu chuỗi lập luận không hở",
                "method": "Mỗi bước phải có "vì... nên..." rõ ràng",
                "example": "Vì ΔABC vuông tại A (gt) → Nên AB² + AC² = BC² (định lý Pythagore)"
            },
            
            # Nếp nhăn 4: DẤU HIỆU NHẬN DIỆN NHANH
            "PATTERN_RECOGNITION_WRINKLE": {
                "purpose": "Nhận diện dạng toán trong 3 giây",
                "method": "Bộ từ khóa + cấu trúc đặc trưng",
                "example": "Thấy "tam giác" + "đường cao" + "trung tuyến" → Nhận diện: Bài toán liên quan trực tâm, trọng tâm"
            },
            
            # Nếp nhăn 5: TỐI ƯU HƯỚNG ĐI
            "OPTIMIZATION_WRINKLE": {
                "purpose": "Chọn đường ngắn nhất trong rừng phương án",
                "method": "So sánh độ phức tạp ước tính",
                "example": "Giải hệ: Phương pháp thế (3 bước) vs Cộng đại số (2 bước) → Chọn cộng đại số"
            }
        }
    
    def _dai_so_patterns(self):
        """DẤU HIỆU NHẬN DIỆN ĐẠI SỐ - ĐÃ TÍCH LŨY QUA NHIỀU ĐỜI"""
        return {
            "HE_PHUONG_TRINH": {
                "keywords": ["hệ", "hai ẩn", "x và y", "giải hệ"],
                "structure": ["{pt1}", "{pt2}", "tìm", "giải"],
                "predicted_scenarios": [
                    {
                        "name": "Hệ đối xứng loại 1",
                        "signature": "f(x,y) = f(y,x)",
                        "solution_chain": ["Đặt S=x+y, P=xy", "Tìm S,P", "Giải pt bậc 2"],
                        "completeness_check": ["Kiểm tra Δ≥0", "ĐK: S²≥4P"]
                    },
                    {
                        "name": "Hệ chứa căn", 
                        "signature": "√", "điều kiện ≥0",
                        "solution_chain": ["Đặt ẩn phụ t=√", "Bình phương có kiểm soát", "Loại nghiệm ngoại lai"],
                        "completeness_check": ["ĐKXĐ cho biểu thức trong căn", "Kiểm tra nghiệm sau bình phương"]
                    }
                ]
            },
            
            "PHUONG_TRINH_BAC_2": {
                "keywords": ["x²", "ax²+bx+c=0", "phương trình bậc hai"],
                "structure": ["dạng tổng quát", "tính delta", "nghiệm"],
                "predicted_scenarios": [
                    {
                        "name": "PT có tham số m",
                        "signature": "chứa m", "với m là tham số",
                        "solution_chain": ["Tính Δ theo m", "Biện luận Δ>0,=0,<0", "Tìm m thỏa điều kiện"],
                        "completeness_check": ["Xét Δ=0 riêng", "Kiểm tra nghiệm kép", "ĐK nghiệm nguyên/dương"]
                    }
                ]
            }
        }
    
    def _dai_so_prediction_chains(self):
        """CHUỖI DỰ ĐOÁN CHO ĐẠI SỐ"""
        return {
            "KHI_THAY_PHUONG_TRINH": {
                "trigger": "Phương trình chứa ẩn ở mẫu",
                "prediction_chain": [
                    "→ Sẽ có ĐKXĐ: mẫu ≠ 0",
                    "→ Sau khi giải phải kiểm tra ĐKXĐ",
                    "→ Có thể quy đồng, khử mẫu",
                    "→ Cẩn thận nhân chéo bị mất nghiệm"
                ]
            },
            
            "KHI_THAY_CAN_THUC": {
                "trigger": "Biểu thức chứa căn √",
                "prediction_chain": [
                    "→ ĐKXĐ: biểu thức trong căn ≥ 0",
                    "→ Có thể cần đặt ẩn phụ t = √(...)",
                    "→ Sau khi bình phương phải kiểm tra nghiệm",
                    "→ Có nghiệm ngoại lai do bình phương"
                ]
            }
        }
    
    def _dai_so_completeness_checks(self):
        """KIỂM TRA ĐỦ/THIẾU CHO ĐẠI SỐ"""
        return {
            "BAT_BUOC": [
                "Đã ghi ĐKXĐ chưa?",
                "Đã kiểm tra nghiệm với ĐKXĐ chưa?",
                "Có bỏ sót nghiệm không?",
                "Kết luận có đủ nghiệm thỏa mãn không?"
            ],
            
            "TUY_Y_NHUNG_QUAN_TRONG": [
                "Có cách giải ngắn hơn không?",
                "Có thể đặt ẩn phụ để đơn giản hóa không?",
                "Có dùng hết giả thiết không?"
            ]
        }

class DeepMathematicalBrain:
    """
    BỘ NÃO TOÁN HỌC SÂU VỚI KHẢ NĂNG DỰ ĐOÁN ĐA TẦNG
    
    TRIẾT LÝ: "Mỗi bài toán là một câu chuyện, não toán học phải đọc được cốt truyện trước khi giải"
    """
    
    def __init__(self):
        self.reflex_chains = MathematicalReflexChain()
        self.scenario_predictor = ScenarioPredictor()
        self.completeness_auditor = CompletenessAuditor()
        self.logic_chain_builder = LogicChainBuilder()
        
        # BỘ NHỚ KINH NGHIỆM - HỌC TỪ CÁC BÀI ĐÃ CHẤM
        self.experience_memory = {
            "common_mistakes": self._load_common_mistakes(),
            "elegant_solutions": self._load_elegant_solutions(),
            "tricky_cases": self._load_tricky_cases()
        }
    
    def analyze_problem_deeply(self, problem_text: str):
        """
        PHÂN TÍCH SÂU BÀI TOÁN - NHƯ THẦY GIỎI ĐỌC ĐỀ
        
        7 BƯỚC ĐỌC HIỂU SÂU:
        1. Quét dấu hiệu (Pattern Scan)
        2. Dự đoán kịch bản (Scenario Prediction) 
        3. Xây chuỗi logic (Logic Chain Building)
        4. Kiểm tra độ đủ (Completeness Audit)
        5. Tối ưu đường đi (Path Optimization)
        6. Dự báo lỗi (Error Forecasting)
        7. Tổng hợp insight (Insight Synthesis)
        """
        
        # BƯỚC 1: QUÉT DẤU HIỆU
        detected_patterns = self._pattern_scan(problem_text)
        
        # BƯỚC 2: DỰ ĐOÁN KỊCH BẢN
        predicted_scenarios = self.scenario_predictor.predict(
            problem_text, 
            detected_patterns
        )
        
        # BƯỚC 3: XÂY CHUỖI LOGIC
        logic_chains = self.logic_chain_builder.build(
            problem_text,
            detected_patterns,
            predicted_scenarios
        )
        
        # BƯỚC 4: KIỂM TRA ĐỘ ĐỦ
        completeness_report = self.completeness_auditor.audit(
            logic_chains,
            detected_patterns
        )
        
        # BƯỚC 5: TỐI ƯU ĐƯỜNG ĐI
        optimized_paths = self._optimize_solution_paths(logic_chains)
        
        # BƯỚC 6: DỰ BÁO LỖI
        error_forecast = self._forecast_common_errors(
            detected_patterns,
            logic_chains
        )
        
        # BƯỚC 7: TỔNG HỢP INSIGHT
        deep_insights = self._synthesize_insights(
            detected_patterns,
            predicted_scenarios,
            logic_chains,
            completeness_report,
            error_forecast
        )
        
        return {
            "detected_patterns": detected_patterns,
            "predicted_scenarios": predicted_scenarios,
            "logic_chains": logic_chains,
            "completeness_report": completeness_report,
            "optimized_paths": optimized_paths,
            "error_forecast": error_forecast,
            "deep_insights": deep_insights,
            "mathematical_wrinkles_applied": self._list_applied_wrinkles()
        }
    
    def _pattern_scan(self, text):
        """QUÉT DẤU HIỆU NHANH - NHƯ MẮT THẦY NHÌN ĐỀ"""
        
        patterns = []
        text_lower = text.lower()
        
        # QUÉT THEO DÒNG HỌ ĐẠI SỐ
        dai_so_patterns = self.reflex_chains.math_lineages["DAI_SO_LINEAGE"]["pattern_recognition"]
        for pattern_name, pattern_data in dai_so_patterns.items():
            keyword_hits = sum(1 for kw in pattern_data["keywords"] if kw in text_lower)
            if keyword_hits >= 2:
                patterns.append({
                    "lineage": "DAI_SO",
                    "pattern": pattern_name,
                    "confidence": min(keyword_hits / 3, 1.0),
                    "signatures": pattern_data.get("signatures", [])
                })
        
        # QUÉT THEO CẤU TRÚC
        structural_patterns = self._scan_structural_patterns(text)
        patterns.extend(structural_patterns)
        
        return patterns
    
    def _scan_structural_patterns(self, text):
        """PHÁT HIỆN CẤU TRÚC ẨN"""
        
        lines = text.split('\n')
        patterns = []
        
        # Kiểm tra cấu trúc "Cho... Tính..."
        if any("cho" in line.lower() and "tính" in line.lower() for line in lines):
            patterns.append({
                "type": "STRUCTURAL",
                "pattern": "CHO_TINH",
                "description": "Cấu trúc 'Cho A, tính B' - thường là bài tính toán trực tiếp"
            })
        
        # Kiểm tra cấu trúc "Chứng minh..."
        if any("chứng minh" in line.lower() for line in lines):
            patterns.append({
                "type": "STRUCTURAL", 
                "pattern": "CHUNG_MINH",
                "description": "Bài chứng minh - cần chuỗi logic chặt chẽ"
            })
        
        # Kiểm tra cấu trúc "Tìm m để..."
        if any("tìm" in line.lower() and "để" in line.lower() for line in lines):
            patterns.append({
                "type": "STRUCTURAL",
                "pattern": "TIM_M_DE",
                "description": "Bài tìm tham số - cần biện luận nhiều trường hợp"
            })
        
        return patterns


class ScenarioPredictor:
    """DỰ ĐOÁN KỊCH BẢN - THẤY TRƯỚC CÁC KHẢ NĂNG"""
    
    def predict(self, problem_text, detected_patterns):
        """
        DỰ ĐOÁN CÁC KỊCH BẢN CÓ THỂ XẢY RA
        
        Như thầy giỏi: "Bài này có thể giải theo 3 hướng, 
        hướng A có 2 trường hợp, hướng B có 1 trường hợp đặc biệt..."
        """
        
        scenarios = []
        
        for pattern in detected_patterns:
            if pattern["lineage"] == "DAI_SO":
                # Dự đoán kịch bản cho đại số
                pattern_name = pattern["pattern"]
                dai_so_patterns = MathematicalReflexChain().math_lineages["DAI_SO_LINEAGE"]["pattern_recognition"]
                
                if pattern_name in dai_so_patterns:
                    pattern_data = dai_so_patterns[pattern_name]
                    
                    # Lấy các kịch bản dự đoán từ pattern
                    for scenario in pattern_data.get("predicted_scenarios", []):
                        # Kiểm tra xem kịch bản này có khớp với đề không
                        if self._scenario_matches(scenario, problem_text):
                            scenarios.append({
                                "pattern": pattern_name,
                                "scenario": scenario["name"],
                                "solution_chain": scenario["solution_chain"],
                                "completeness_check": scenario["completeness_check"],
                                "probability": self._calculate_scenario_probability(scenario, problem_text)
                            })
        
        # Sắp xếp theo xác suất
        scenarios.sort(key=lambda x: x["probability"], reverse=True)
        
        return scenarios
    
    def _scenario_matches(self, scenario, problem_text):
        """Kiểm tra kịch bản có khớp với đề không"""
        text_lower = problem_text.lower()
        
        # Kiểm tra signature
        signatures = scenario.get("signature", "")
        if isinstance(signatures, str):
            signatures = [signatures]
        
        return any(sig in text_lower for sig in signatures if sig)
    
    def _calculate_scenario_probability(self, scenario, problem_text):
        """Tính xác suất kịch bản xảy ra"""
        # Dựa trên độ phù hợp của signature
        text_lower = problem_text.lower()
        signatures = scenario.get("signature", "")
        
        if isinstance(signatures, str):
            signatures = [signatures]
        
        hit_count = sum(1 for sig in signatures if sig and sig in text_lower)
        total_sigs = len([sig for sig in signatures if sig])
        
        return hit_count / total_sigs if total_sigs > 0 else 0.5


class CompletenessAuditor:
    """KIỂM TRA ĐỘ ĐỦ - KHÔNG ĐỂ SÓT TRƯỜNG HỢP"""
    
    def audit(self, logic_chains, detected_patterns):
        """
        KIỂM TRA XEM GIẢI PHÁP CÓ ĐỦ CHẶT CHẼ KHÔNG
        
        Như thầy khó tính: "Em xét hết trường hợp chưa? 
        Điều kiện đủ chưa? Có sót nghiệm không?"
        """
        
        audit_report = {
            "missing_conditions": [],
            "unchecked_cases": [],
            "logical_gaps": [],
            "completeness_score": 0
        }
        
        # Kiểm tra theo từng dòng họ toán học
        for pattern in detected_patterns:
            lineage = pattern["lineage"]
            pattern_name = pattern["pattern"]
            
            # Lấy checklist cho dòng họ này
            lineage_data = MathematicalReflexChain().math_lineages.get(f"{lineage}_LINEAGE", {})
            checklists = lineage_data.get("completeness_checks", {})
            
            # Áp dụng checklist
            for checklist_type, checklist_items in checklists.items():
                for item in checklist_items:
                    # Kiểm tra xem logic chain có đáp ứng item này không
                    if not self._checklist_item_covered(item, logic_chains):
                        if checklist_type == "BAT_BUOC":
                            audit_report["missing_conditions"].append({
                                "item": item,
                                "severity": "HIGH",
                                "pattern": pattern_name
                            })
                        else:
                            audit_report["unchecked_cases"].append({
                                "item": item, 
                                "severity": "MEDIUM",
                                "pattern": pattern_name
                            })
        
        # Tính điểm độ đủ
        total_checks = len(audit_report["missing_conditions"]) + len(audit_report["unchecked_cases"])
        audit_report["completeness_score"] = max(0, 100 - total_checks * 10)
        
        return audit_report
    
    def _checklist_item_covered(self, checklist_item, logic_chains):
        """Kiểm tra xem checklist item đã được đáp ứng chưa"""
        # Đơn giản hóa: kiểm tra từ khóa trong logic chains
        logic_text = str(logic_chains).lower()
        item_keywords = checklist_item.lower().split()
        
        return any(keyword in logic_text for keyword in item_keywords if len(keyword) > 2)


class LogicChainBuilder:
    """XÂY DỰNG CHUỖI LOGIC CHẶT CHẼ - MẮT XÍCH KHÔNG HỞ"""
    
    def build(self, problem_text, detected_patterns, predicted_scenarios):
        """
        XÂY DỰNG CHUỖI LOGIC TỐI ƯU
        
        Như thầy thiết kế bài giảng: "Dạy theo trình tự nào để học sinh hiểu sâu nhất?"
        """
        
        chains = []
        
        # Xây chain cho mỗi pattern
        for pattern in detected_patterns:
            chain = {
                "pattern": pattern["pattern"],
                "lineage": pattern["lineage"],
                "steps": [],
                "alternative_paths": [],
                "logical_connections": []
            }
            
            # Thêm các bước cơ bản
            basic_steps = self._get_basic_steps(pattern)
            chain["steps"].extend(basic_steps)
            
            # Thêm các nhánh dựa trên kịch bản dự đoán
            for scenario in predicted_scenarios:
                if scenario["pattern"] == pattern["pattern"]:
                    scenario_chain = {
                        "scenario": scenario["scenario"],
                        "steps": scenario["solution_chain"],
                        "completeness_checks": scenario["completeness_check"]
                    }
                    chain["alternative_paths"].append(scenario_chain)
            
            # Xây dựng kết nối logic giữa các bước
            chain["logical_connections"] = self._build_logical_connections(chain["steps"])
            
            chains.append(chain)
        
        return chains
    
    def _get_basic_steps(self, pattern):
        """Lấy các bước cơ bản cho pattern"""
        
        steps = []
        
        if pattern["lineage"] == "DAI_SO":
            if pattern["pattern"] == "HE_PHUONG_TRINH":
                steps = [
                    "Bước 1: Đặt điều kiện xác định (nếu có)",
                    "Bước 2: Nhận dạng loại hệ (đối xứng, đẳng cấp, chứa căn...)",
                    "Bước 3: Chọn phương pháp phù hợp",
                    "Bước 4: Biến đổi hệ về dạng đơn giản",
                    "Bước 5: Giải từng phương trình",
                    "Bước 6: Kiểm tra nghiệm với điều kiện",
                    "Bước 7: Kết luận tập nghiệm"
                ]
        
        return steps
    
    def _build_logical_connections(self, steps):
        """Xây dựng kết nối logic giữa các bước"""
        
        connections = []
        for i in range(len(steps) - 1):
            current_step = steps[i]
            next_step = steps[i + 1]
            
            # Tạo connection kiểu "Vì... nên..."
            connection = self._create_logical_bridge(current_step, next_step)
            connections.append(connection)
        
        return connections
    
    def _create_logical_bridge(self, step1, step2):
        """Tạo cầu nối logic giữa 2 bước"""
        
        # Phân tích từ khóa để tạo bridge phù hợp
        if "điều kiện" in step1 and "nhận dạng" in step2:
            return "Sau khi xác định điều kiện, ta mới phân loại được bài toán"
        elif "nhận dạng" in step1 and "chọn phương pháp" in step2:
            return "Dựa vào loại bài đã nhận dạng, ta chọn phương pháp tối ưu"
        elif "giải" in step1 and "kiểm tra" in step2:
            return "Sau khi có nghiệm, phải kiểm tra lại với điều kiện ban đầu"
        
        return "Bước tiếp theo cần thực hiện"


# ============================================
# TÍCH HỢP VÀO SUPERBRAIN V12+
# ============================================

class SuperBrainV12_DeepReasoning:
    """
    SUPERBRAIN V12+ VỚI BỘ NÃO SUY LUẬN SÂU
    
    Kết hợp:
    1. Trí Tâm V10 (Mathematical Reasoning ZeroCost)
    2. 21 Tinh Hoa SuperBrain V12
    3. Deep Mathematical Brain (Nếp nhăn suy luận)
    """
    
    def __init__(self):
        print("🧠 Đang khởi động BỘ NÃO TOÁN HỌC SÂU...")
        
        # 3 LỚP TRÍ TUỆ
        self.layer1_trí_tâm = TríTâmV10Engine()  # Xử lý cơ bản
        self.layer2_patterns = DeepMathematicalBrain()  # Nhận diện sâu
        self.layer3_reasoning = MathematicalReflexChain()  # Suy luận nâng cao
        
        # MODULES HIỆN CÓ
        self.adn_solver = ADN_Solver()
        self.reader = Reader5Passes()
        self.error_detector = EnhancedErrorDetector()
        self.scorer = FairScorer()
        
        # BỘ NHỚ KINH NGHIỆM
        self.experience_db = self._build_experience_database()
        
    def _build_experience_database(self):
        """XÂY DỰNG CƠ SỞ DỮ LIỆU KINH NGHIỆM"""
        
        return {
            "case_studies": {
                # Các bài toán đặc trưng đã gặp
                "CASE_001": {
                    "problem": "Giải hệ phương trình đối xứng loại 1",
                    "solution_pattern": "Đặt S=x+y, P=xy",
                    "common_errors": ["Quên điều kiện S²≥4P", "Không kiểm tra nghiệm âm"],
                    "elegant_solution": "Dùng tính đối xứng để rút gọn"
                },
                # Thêm nhiều case khác...
            },
            
            "solution_templates": {
                # Các template giải nhanh
                "TEMPLATE_HPT_DOI_XUNG": [
                    "B1: Nhận diện đối xứng (f(x,y)=f(y,x))",
                    "B2: Đặt S=x+y, P=xy",
                    "B3: Chuyển hệ về S,P",
                    "B4: Giải hệ S,P",
                    "B5: Tìm x,y từ S,P (x,y là nghiệm pt X²-SX+P=0)",
                    "B6: Kiểm tra Δ=S²-4P≥0"
                ]
            },
            
            "prediction_rules": {
                # Các quy tắc dự đoán
                "RULE_001": "Nếu bài có √(ax+b) và √(cx+d) → nghĩ đến đặt ẩn phụ t=√(...)",
                "RULE_002": "Nếu bài có x²+y² và x+y → nghĩ đến (x+y)² = x²+y²+2xy",
                "RULE_003": "Nếu bài hình có 'trung điểm' và 'song song' → nghĩ đến đường trung bình"
            }
        }
    
    def grade_with_deep_reasoning(self, student_submission):
        """
        CHẤM BÀI VỚI SUY LUẬN SÂU - 5 LỚP PHÂN TÍCH
        
        Lớp 1: Xử lý OCR & Toán học cơ bản (Trí Tâm V10)
        Lớp 2: Nhận diện pattern & dự đoán kịch bản
        Lớp 3: Xây chuỗi logic & kiểm tra độ đủ
        Lớp 4: So sánh với ADN & phát hiện lỗi
        Lớp 5: Đánh giá sâu & đề xuất cải thiện
        """
        
        print(f"\n🔍 BẮT ĐẦU PHÂN TÍCH SÂU CHO: {student_submission['name']}")
        
        # LỚP 1: XỬ LÝ CƠ BẢN
        print("  📄 Lớp 1: Xử lý OCR & Toán học cơ bản...")
        v10_result = self.layer1_trí_tâm.process_student_work(
            student_submission.get("images", student_submission.get("ocr_text", ""))
        )
        
        # LỚP 2: NHẬN DIỆN SÂU
        print("  🧩 Lớp 2: Nhận diện pattern & dự đoán kịch bản...")
        deep_analysis = self.layer2_patterns.analyze_problem_deeply(
            v10_result["final_text"]
        )
        
        # LỚP 3: XÂY CHUỖI LOGIC
        print("  🔗 Lớp 3: Xây chuỗi logic & kiểm tra độ đủ...")
        logic_evaluation = self._evaluate_logic_chains(
            deep_analysis["logic_chains"],
            deep_analysis["completeness_report"]
        )
        
        # LỚP 4: SO SÁNH VỚI ADN
        print("  ⚖️  Lớp 4: So sánh với ADN & phát hiện lỗi...")
        adn_solution = self.adn_solver.solve(
            student_submission.get("problem_text", v10_result["final_text"])
        )
        
        error_analysis = self.error_detector.detect_errors(
            self._convert_to_student_steps(v10_result["final_text"]),
            adn_solution["solution_steps"] if adn_solution else []
        )
        
        # LỚP 5: ĐÁNH GIÁ SÂU
        print("  🎯 Lớp 5: Đánh giá sâu & đề xuất cải thiện...")
        deep_evaluation = self._deep_evaluation(
            v10_result,
            deep_analysis,
            logic_evaluation,
            error_analysis,
            adn_solution
        )
        
        # TÍNH ĐIỂM THÔNG MINH
        print("  📊 Tính điểm với suy luận sâu...")
        intelligent_score = self._calculate_intelligent_score(
            deep_evaluation,
            error_analysis
        )
        
        return {
            "student_info": student_submission["name"],
            "v10_processing": v10_result,
            "deep_analysis": deep_analysis,
            "logic_evaluation": logic_evaluation,
            "error_analysis": error_analysis,
            "deep_evaluation": deep_evaluation,
            "intelligent_scoring": intelligent_score,
            "pedagogical_insights": self._generate_pedagogical_insights(deep_evaluation)
        }
    
    def _evaluate_logic_chains(self, logic_chains, completeness_report):
        """ĐÁNH GIÁ CHUỖI LOGIC"""
        
        evaluation = {
            "strengths": [],
            "weaknesses": [],
            "logical_gaps": [],
            "completeness_score": completeness_report["completeness_score"]
        }
        
        # Phân tích từng chain
        for chain in logic_chains:
            # Kiểm tra độ chặt chẽ
            connections = chain.get("logical_connections", [])
            if len(connections) < len(chain.get("steps", [])) - 1:
                evaluation["weaknesses"].append(f"Chain {chain['pattern']}: Thiếu kết nối logic giữa các bước")
            
            # Kiểm tra alternative paths
            alt_paths = chain.get("alternative_paths", [])
            if not alt_paths:
                evaluation["weaknesses"].append(f"Chain {chain['pattern']}: Không xét phương án thay thế")
            else:
                evaluation["strengths"].append(f"Chain {chain['pattern']}: Có xét {len(alt_paths)} phương án")
        
        return evaluation
    
    def _deep_evaluation(self, v10_result, deep_analysis, logic_eval, error_analysis, adn_solution):
        """ĐÁNH GIÁ SÂU - PHÂN TÍCH ĐA CHIỀU"""
        
        return {
            "mathematical_maturity": self._assess_mathematical_maturity(
                v10_result, deep_analysis
            ),
            "problem_solving_style": self._identify_solving_style(v10_result),
            "conceptual_understanding": self._assess_conceptual_understanding(
                error_analysis, adn_solution
            ),
            "logical_rigor_score": logic_eval["completeness_score"],
            "prediction_accuracy": self._calculate_prediction_accuracy(
                deep_analysis["predicted_scenarios"],
                v10_result["final_text"]
            )
        }
    
    def _assess_mathematical_maturity(self, v10_result, deep_analysis):
        """ĐÁNH GIÁ ĐỘ TRƯỞNG THÀNH TOÁN HỌC"""
        
        text = v10_result["final_text"]
        maturity_score = 0
        
        # Cộng điểm cho các dấu hiệu trưởng thành
        if "vì" in text and "nên" in text:
            maturity_score += 20  # Biết lập luận
        
        if any(keyword in text for keyword in ["điều kiện", "ĐKXĐ", "TMĐK"]):
            maturity_score += 30  # Ý thức về điều kiện
        
        if "kiểm tra" in text or "thử lại" in text:
            maturity_score += 25  # Có thói quen kiểm tra
        
        if len(deep_analysis["detected_patterns"]) > 1:
            maturity_score += 25  # Nhận diện được nhiều pattern
        
        return {
            "score": min(maturity_score, 100),
            "level": self._get_maturity_level(maturity_score)
        }
    
    def _identify_solving_style(self, v10_result):
        """NHẬN DIỆN PHONG CÁCH GIẢI TOÁN"""
        
        text = v10_result["final_text"]
        
        # Phân tích từ khóa
        keywords_count = {
            "analytic": sum(1 for kw in ["vì", "do", "nên", "suy ra", "⇒"] if kw in text),
            "computational": sum(1 for kw in ["=", "+", "-", "×", "÷"] if kw in text),
            "geometric": sum(1 for kw in ["tam giác", "góc", "đường", "hình"] if kw in text),
            "systematic": sum(1 for kw in ["bước", "thứ nhất", "thứ hai", "cuối cùng"] if kw in text)
        }
        
        # Xác định style chủ đạo
        dominant_style = max(keywords_count, key=keywords_count.get)
        
        styles = {
            "analytic": "Phân tích logic",
            "computational": "Tính toán thuần túy", 
            "geometric": "Tư duy hình học",
            "systematic": "Hệ thống từng bước"
        }
        
        return {
            "dominant_style": styles.get(dominant_style, "Hỗn hợp"),
            "style_profile": keywords_count,
            "recommendation": self._get_style_recommendation(dominant_style)
        }
    
    def _get_style_recommendation(self, style):
        """ĐỀ XUẤT CẢI THIỆN THEO PHONG CÁCH"""
        
        recommendations = {
            "analytic": "Tiếp tục phát huy tư duy logic. Thử áp dụng vào các bài phức tạp hơn.",
            "computational": "Cẩn thận với tính toán. Nên kiểm tra lại từng bước.",
            "geometric": "Rất tốt cho hình học. Cần bổ sung tư duy đại số.",
            "systematic": "Tốt cho bài dài. Cần linh hoạt hơn với bài ngắn."
        }
        
        return recommendations.get(style, "Cân bằng các phong cách giải toán.")

# ============================================
# TEST VỚI BÀI TOÁN THỰC TẾ
# ============================================

if __name__ == "__main__":
    print("🧪 TEST BỘ NÃO TOÁN HỌC SÂU...")
    
    # Tạo bộ não mới
    deep_brain = SuperBrainV12_DeepReasoning()
    
    # Bài toán mẫu
    test_problem = """
    Giải hệ phương trình:
    { x + y = 5
    { x² + y² = 13
    
    Tìm x, y.
    """
    
    student_solution = """
    Ta có: x + y = 5 (1)
    và x² + y² = 13 (2)
    
    Từ (1): y = 5 - x
    Thế vào (2): x² + (5-x)² = 13
    ⇔ x² + 25 - 10x + x² = 13
    ⇔ 2x² - 10x + 12 = 0
    ⇔ x² - 5x + 6 = 0
    ⇔ (x-2)(x-3) = 0
    ⇔ x = 2 hoặc x = 3
    
    Với x=2 ⇒ y=3
    Với x=3 ⇒ y=2
    
    Vậy hệ có nghiệm (2;3) và (3;2).
    """
    
    # Phân tích sâu
    result = deep_brain.grade_with_deep_reasoning({
        "name": "Học sinh Test",
        "problem_text": test_problem,
        "ocr_text": student_solution
    })
    
    print("\n📊 KẾT QUẢ PHÂN TÍCH SÂU:")
    print(f"Độ trưởng thành toán học: {result['deep_evaluation']['mathematical_maturity']['level']}")
    print(f"Phong cách giải: {result['deep_evaluation']['problem_solving_style']['dominant_style']}")
    print(f"Điểm logic: {result['deep_evaluation']['logical_rigor_score']}/100")
    print(f"Độ chính xác dự đoán: {result['deep_evaluation']['prediction_accuracy']:.1%}")

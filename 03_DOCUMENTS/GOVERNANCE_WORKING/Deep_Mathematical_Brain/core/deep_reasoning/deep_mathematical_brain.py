# core/deep_reasoning/deep_mathematical_brain.py
"""
CLASS 2: DEEP MATHEMATICAL BRAIN - BỘ NÃO PHÂN TÍCH SÂU
7 bước đọc hiểu sâu như thầy giỏi
"""

from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
import re
from collections import defaultdict

from .mathematical_reflex_chain import (
    MathematicalReflexChain, 
    MathematicalWrinkle,
    MathPattern,
    ScenarioPrediction
)

class AnalysisDepth(Enum):
    """ĐỘ SÂU PHÂN TÍCH"""
    SURFACE = 1      # Quét bề mặt
    INTERMEDIATE = 2 # Phân tích trung bình  
    DEEP = 3         # Phân tích sâu
    EXTREME = 4      # Phân tích cực sâu

@dataclass
class ProblemInsight:
    """INSIGHT SÂU RÚT RA TỪ BÀI TOÁN"""
    insight_type: str
    content: str
    depth_level: int
    evidence: List[str]
    applications: List[str]
    related_patterns: List[str]
    confidence: float = 1.0

@dataclass
class StepAnalysis:
    """PHÂN TÍCH CHI TIẾT MỘT BƯỚC GIẢI"""
    step_number: int
    raw_content: str
    cleaned_content: str
    mathematical_operations: List[str]
    logical_connectors: List[str]
    variables_involved: List[str]
    assumptions_made: List[str]
    completeness_status: str  # COMPLETE, PARTIAL, INCOMPLETE
    quality_score: float  # 0-1
    potential_issues: List[str]
    improvement_suggestions: List[str]

@dataclass
class ChainAnalysis:
    """PHÂN TÍCH CHUỖI LOGIC"""
    chain_id: str
    steps: List[StepAnalysis]
    logical_flow: List[Dict]
    connection_strengths: List[float]
    weakest_links: List[Tuple[int, int, str]]
    overall_coherence: float
    missing_connections: List[str]
    suggested_bridges: List[str]

class DeepMathematicalBrain:
    """
    BỘ NÃO TOÁN HỌC SÂU - 7 BƯỚC ĐỌC HIỂU
    
    Bước 1: Quét dấu hiệu bề mặt (Surface Scan)
    Bước 2: Nhận diện mẫu sâu (Deep Pattern Recognition)
    Bước 3: Dự đoán kịch bản đa tầng (Multi-layer Scenario Prediction)
    Bước 4: Xây chuỗi logic chặt (Tight Logic Chain Building)
    Bước 5: Kiểm tra đủ/thiếu toàn diện (Comprehensive Completeness Audit)
    Bước 6: Tối ưu đường đi thông minh (Intelligent Path Optimization)
    Bước 7: Tổng hợp insight đa chiều (Multi-dimensional Insight Synthesis)
    """
    
    def __init__(self, reflex_chain: MathematicalReflexChain):
        self.reflex_chain = reflex_chain
        self.analysis_depth = AnalysisDepth.DEEP
        self.insight_database = self._initialize_insight_database()
        self.step_analyzer = StepAnalyzer()
        self.chain_builder = LogicChainBuilder()
        self.optimizer = SolutionOptimizer()
        self.insight_synthesizer = InsightSynthesizer()
        
    def analyze_problem_deeply(self, problem_data: Dict) -> Dict:
        """
        PHÂN TÍCH SÂU BÀI TOÁN - 7 BƯỚC
        
        Args:
            problem_data: {
                "problem_text": "Nội dung đề bài",
                "student_solution": "Bài làm học sinh (nếu có)",
                "context": "Ngữ cảnh (lớp, chương, mục)",
                "teacher_notes": "Ghi chú của giáo viên (nếu có)",
                "expected_outcome": "Kết quả mong đợi (nếu có)"
            }
        
        Returns:
            Dict: Kết quả phân tích sâu 7 bước
        """
        
        print(f"\n🧠 BẮT ĐẦU PHÂN TÍCH SÂU - ĐỘ SÂU: {self.analysis_depth.name}")
        
        results = {}
        
        # BƯỚC 1: QUÉT DẤU HIỆU BỀ MẶT
        print("  🔍 Bước 1: Quét dấu hiệu bề mặt...")
        surface_scan = self._surface_scan(problem_data["problem_text"])
        results["surface_scan"] = surface_scan
        
        # BƯỚC 2: NHẬN DIỆN MẪU SÂU
        print("  🧩 Bước 2: Nhận diện mẫu sâu...")
        pattern_recognition = self._deep_pattern_recognition(
            problem_data["problem_text"],
            surface_scan
        )
        results["pattern_recognition"] = pattern_recognition
        
        # BƯỚC 3: DỰ ĐOÁN KỊCH BẢN ĐA TẦNG
        print("  📊 Bước 3: Dự đoán kịch bản đa tầng...")
        scenario_prediction = self._multi_layer_scenario_prediction(
            problem_data["problem_text"],
            pattern_recognition["primary_pattern"]
        )
        results["scenario_prediction"] = scenario_prediction
        
        # Nếu có bài làm học sinh, phân tích sâu
        if "student_solution" in problem_data and problem_data["student_solution"]:
            # BƯỚC 4: XÂY CHUỖI LOGIC CHẶT
            print("  🔗 Bước 4: Xây chuỗi logic chặt...")
            logic_chain_analysis = self._build_tight_logic_chain(
                problem_data["student_solution"],
                pattern_recognition
            )
            results["logic_chain_analysis"] = logic_chain_analysis
            
            # BƯỚC 5: KIỂM TRA ĐỦ/THIẾU TOÀN DIỆN
            print("  ✅ Bước 5: Kiểm tra đủ/thiếu toàn diện...")
            completeness_audit = self._comprehensive_completeness_audit(
                problem_data["student_solution"],
                pattern_recognition,
                logic_chain_analysis
            )
            results["completeness_audit"] = completeness_audit
            
            # BƯỚC 6: TỐI ƯU ĐƯỜNG ĐI THÔNG MINH
            print("  ⚡ Bước 6: Tối ưu đường đi thông minh...")
            path_optimization = self._intelligent_path_optimization(
                problem_data["student_solution"],
                pattern_recognition,
                scenario_prediction
            )
            results["path_optimization"] = path_optimization
        
        # BƯỚC 7: TỔNG HỢP INSIGHT ĐA CHIỀU
        print("  💡 Bước 7: Tổng hợp insight đa chiều...")
        insight_synthesis = self._multi_dimensional_insight_synthesis(
            problem_data,
            results
        )
        results["insight_synthesis"] = insight_synthesis
        
        # ĐÁNH GIÁ TỔNG THỂ
        print("  📈 Đánh giá tổng thể...")
        overall_assessment = self._overall_assessment(results)
        results["overall_assessment"] = overall_assessment
        
        print(f"✅ HOÀN THÀNH PHÂN TÍCH SÂU")
        
        return results
    
    def _surface_scan(self, problem_text: str) -> Dict:
        """
        BƯỚC 1: QUÉT DẤU HIỆU BỀ MẶT
        
        Phát hiện nhanh các yếu tố cơ bản trong 1-2 giây
        """
        
        problem_lower = problem_text.lower()
        
        scan_results = {
            "length_chars": len(problem_text),
            "length_words": len(problem_text.split()),
            "has_equations": bool(re.search(r'[=≠<>≤≥]', problem_text)),
            "has_inequalities": bool(re.search(r'[<>≤≥]', problem_text)),
            "has_square_roots": bool('√' in problem_text or 'căn' in problem_lower),
            "has_fractions": bool('/' in problem_text or 'phân số' in problem_lower),
            "has_variables": bool(re.search(r'[a-zA-Z]', problem_text)),
            "has_numbers": bool(re.search(r'\d+', problem_text)),
            "has_geometry_terms": bool(re.search(r'tam giác|góc|đường|hình', problem_lower)),
            "has_proof_keywords": bool(re.search(r'chứng minh|cm|cmt', problem_lower)),
            "has_find_keywords": bool(re.search(r'tìm|tính|cho biết', problem_lower)),
            "has_conditions": bool(re.search(r'với|điều kiện|đk|biết rằng', problem_lower)),
            "sentence_structure": self._analyze_sentence_structure(problem_text),
            "mathematical_density": self._calculate_mathematical_density(problem_text),
            "complexity_estimate": self._estimate_complexity(problem_text)
        }
        
        # Phát hiện loại bài cơ bản
        problem_type = self._detect_basic_problem_type(problem_lower)
        scan_results["basic_problem_type"] = problem_type
        
        # Tìm từ khóa quan trọng
        important_keywords = self._extract_important_keywords(problem_text)
        scan_results["important_keywords"] = important_keywords
        
        return scan_results
    
    def _deep_pattern_recognition(self, problem_text: str, 
                                 surface_scan: Dict) -> Dict:
        """
        BƯỚC 2: NHẬN DIỆN MẪU SÂU
        
        Không chỉ nhận diện pattern, mà hiểu sâu cấu trúc ẩn
        """
        
        # Kích hoạt nếp nhăn nhận diện mẫu
        context = {
            "problem_text": problem_text,
            "surface_scan": surface_scan,
            "analysis_depth": self.analysis_depth.value
        }
        
        pattern_result = self.reflex_chain.activate_wrinkle(
            MathematicalWrinkle.PATTERN_RECOG,
            context
        )
        
        if pattern_result["status"] != "ACTIVATED":
            return {"error": "Không thể nhận diện pattern"}
        
        analysis_result = pattern_result["analysis_result"]
        
        # PHÂN TÍCH SÂU THÊM CHO MẪU CHÍNH
        primary_pattern = analysis_result.get("primary_pattern")
        if primary_pattern:
            deep_analysis = self._analyze_pattern_deeply(
                primary_pattern,
                problem_text
            )
            analysis_result["deep_pattern_analysis"] = deep_analysis
        
        # TÌM CÁC MẪU PHỤ (SUBPATTERNS)
        subpatterns = self._find_subpatterns(problem_text, primary_pattern)
        analysis_result["subpatterns"] = subpatterns
        
        # PHÂN TÍCH QUAN HỆ GIỮA CÁC MẪU
        if len(analysis_result.get("all_patterns", [])) > 1:
            pattern_relationships = self._analyze_pattern_relationships(
                analysis_result["all_patterns"],
                problem_text
            )
            analysis_result["pattern_relationships"] = pattern_relationships
        
        return analysis_result
    
    def _multi_layer_scenario_prediction(self, problem_text: str,
                                       primary_pattern: Optional[Dict]) -> Dict:
        """
        BƯỚC 3: DỰ ĐOÁN KỊCH BẢN ĐA TẦNG
        
        Dự đoán không chỉ 1 kịch bản, mà nhiều lớp:
        Lớp 1: Kịch bản giải thuật (algorithmic)
        Lớp 2: Kịch bản lỗi thường gặp (common errors)
        Lớp 3: Kịch bản tối ưu (optimization)
        Lớp 4: Kịch bản mở rộng (extension)
        """
        
        if not primary_pattern:
            return {"error": "Không có pattern chính để dự đoán"}
        
        context = {
            "problem_text": problem_text,
            "primary_pattern": primary_pattern["pattern_name"],
            "pattern_confidence": primary_pattern["match_score"]
        }
        
        # Kích hoạt nếp nhăn dự đoán
        prediction_result = self.reflex_chain.activate_wrinkle(
            MathematicalWrinkle.PREDICTION,
            context
        )
        
        if prediction_result["status"] != "ACTIVATED":
            return {"error": "Không thể dự đoán kịch bản"}
        
        base_predictions = prediction_result["analysis_result"]
        
        # LỚP 1: KỊCH BẢN GIẢI THUẬT
        algorithmic_scenarios = self._predict_algorithmic_scenarios(
            problem_text,
            primary_pattern
        )
        
        # LỚP 2: KỊCH BẢN LỖI THƯỜNG GẶP
        error_scenarios = self._predict_error_scenarios(
            problem_text,
            primary_pattern
        )
        
        # LỚP 3: KỊCH BẢN TỐI ƯU
        optimization_scenarios = self._predict_optimization_scenarios(
            problem_text,
            primary_pattern
        )
        
        # LỚP 4: KỊCH BẢN MỞ RỘNG
        extension_scenarios = self._predict_extension_scenarios(
            problem_text,
            primary_pattern
        )
        
        # TỔNG HỢP ĐA TẦNG
        multi_layer_predictions = {
            "layer1_algorithmic": algorithmic_scenarios,
            "layer2_error": error_scenarios,
            "layer3_optimization": optimization_scenarios,
            "layer4_extension": extension_scenarios,
            "prediction_confidence": self._calculate_multi_layer_confidence(
                algorithmic_scenarios,
                error_scenarios,
                optimization_scenarios,
                extension_scenarios
            ),
            "recommended_primary_scenario": self._select_primary_scenario(
                algorithmic_scenarios
            )
        }
        
        # Kết hợp với dự đoán cơ bản
        combined = {
            **base_predictions,
            **multi_layer_predictions
        }
        
        return combined
    
    def _build_tight_logic_chain(self, student_solution: str,
                                pattern_recognition: Dict) -> Dict:
        """
        BƯỚC 4: XÂY CHUỖI LOGIC CHẶT
        
        Không chỉ phân tích từng bước, mà kiểm tra sự kết nối chặt chẽ
        giữa các bước, phát hiện lỗ hổng logic ẩn
        """
        
        # PHÂN TÍCH TỪNG BƯỚC CHI TIẾT
        step_analyses = self.step_analyzer.analyze_steps(student_solution)
        
        # XÂY DỰNG CHUỖI LOGIC
        logic_chain = self.chain_builder.build_chain(step_analyses)
        
        # KIỂM TRA ĐỘ CHẶT CHẼ
        tightness_analysis = self._analyze_chain_tightness(logic_chain)
        
        # PHÁT HIỆN LỖ HỔNG LOGIC ẨN
        hidden_gaps = self._detect_hidden_logical_gaps(logic_chain, pattern_recognition)
        
        # ĐÁNH GIÁ CHẤT LƯỢNG CHUỖI
        quality_assessment = self._assess_chain_quality(logic_chain, tightness_analysis)
        
        return {
            "step_analyses": step_analyses,
            "logic_chain": logic_chain,
            "tightness_analysis": tightness_analysis,
            "hidden_gaps": hidden_gaps,
            "quality_assessment": quality_assessment,
            "overall_coherence_score": quality_assessment.get("coherence_score", 0)
        }
    
    def _comprehensive_completeness_audit(self, student_solution: str,
                                         pattern_recognition: Dict,
                                         logic_chain: Dict) -> Dict:
        """
        BƯỚC 5: KIỂM TRA ĐỦ/THIẾU TOÀN DIỆN
        
        4 mức độ kiểm tra:
        Mức 1: Kiểm tra cơ bản (Basic)
        Mức 2: Kiểm tra theo pattern (Pattern-based)
        Mức 3: Kiểm tra logic (Logic-based)
        Mức 4: Kiểm tra ngữ cảnh (Context-based)
        """
        
        audit_results = {}
        
        # MỨC 1: KIỂM TRA CƠ BẢN
        basic_audit = self._basic_completeness_audit(student_solution)
        audit_results["basic_audit"] = basic_audit
        
        # MỨC 2: KIỂM TRA THEO PATTERN
        if pattern_recognition.get("primary_pattern"):
            pattern_audit = self._pattern_based_completeness_audit(
                student_solution,
                pattern_recognition["primary_pattern"]
            )
            audit_results["pattern_audit"] = pattern_audit
        
        # MỨC 3: KIỂM TRA LOGIC
        logic_audit = self._logic_based_completeness_audit(
            logic_chain["logic_chain"]
        )
        audit_results["logic_audit"] = logic_audit
        
        # MỨC 4: KIỂM TRA NGỮ CẢNH
        context_audit = self._context_based_completeness_audit(
            student_solution,
            pattern_recognition
        )
        audit_results["context_audit"] = context_audit
        
        # TỔNG HỢP ĐIỂM SỐ
        overall_score = self._calculate_overall_completeness_score(audit_results)
        audit_results["overall_completeness_score"] = overall_score
        audit_results["completeness_level"] = self._determine_completeness_level(overall_score)
        
        return audit_results
    
    def _intelligent_path_optimization(self, student_solution: str,
                                     pattern_recognition: Dict,
                                     scenario_prediction: Dict) -> Dict:
        """
        BƯỚC 6: TỐI ƯU ĐƯỜNG ĐI THÔNG MINH
        
        Phân tích đường đi hiện tại, đề xuất đường đi tối ưu
        dựa trên multiple criteria:
        1. Độ ngắn (Brevity)
        2. Độ rõ (Clarity)
        3. Độ chặt (Rigor)
        4. Độ sáng tạo (Creativity)
        """
        
        # PHÂN TÍCH ĐƯỜNG ĐI HIỆN TẠI
        current_path_analysis = self.optimizer.analyze_current_path(student_solution)
        
        # SINH CÁC PHƯƠNG ÁN THAY THẾ
        alternative_paths = self.optimizer.generate_alternative_paths(
            student_solution,
            pattern_recognition,
            scenario_prediction
        )
        
        # ĐÁNH GIÁ CÁC PHƯƠNG ÁN THEO MULTI-CRITERIA
        evaluated_paths = self.optimizer.evaluate_paths_by_criteria(
            current_path_analysis,
            alternative_paths
        )
        
        # CHỌN PHƯƠNG ÁN TỐI ƯU
        optimal_path = self.optimizer.select_optimal_path(evaluated_paths)
        
        # ĐỀ XUẤT CẢI THIỆN CỤ THỂ
        improvement_suggestions = self.optimizer.generate_improvement_suggestions(
            current_path_analysis,
            optimal_path
        )
        
        return {
            "current_path_analysis": current_path_analysis,
            "alternative_paths": alternative_paths,
            "evaluated_paths": evaluated_paths,
            "optimal_path": optimal_path,
            "improvement_suggestions": improvement_suggestions,
            "optimization_potential": self._calculate_optimization_potential(
                current_path_analysis,
                optimal_path
            )
        }
    
    def _multi_dimensional_insight_synthesis(self, problem_data: Dict,
                                           previous_results: Dict) -> Dict:
        """
        BƯỚC 7: TỔNG HỢP INSIGHT ĐA CHIỀU
        
        Trích xuất insight từ nhiều góc độ:
        1. Mathematical Insight (Sự thật toán học)
        2. Pedagogical Insight (Góc độ sư phạm)
        3. Cognitive Insight (Góc độ nhận thức)
        4. Historical Insight (Góc độ lịch sử)
        5. Creative Insight (Góc độ sáng tạo)
        """
        
        insights = {}
        
        # 1. MATHEMATICAL INSIGHT
        mathematical_insights = self.insight_synthesizer.extract_mathematical_insights(
            problem_data,
            previous_results
        )
        insights["mathematical_insights"] = mathematical_insights
        
        # 2. PEDAGOGICAL INSIGHT
        pedagogical_insights = self.insight_synthesizer.extract_pedagogical_insights(
            problem_data,
            previous_results
        )
        insights["pedagogical_insights"] = pedagogical_insights
        
        # 3. COGNITIVE INSIGHT
        cognitive_insights = self.insight_synthesizer.extract_cognitive_insights(
            problem_data,
            previous_results
        )
        insights["cognitive_insights"] = cognitive_insights
        
        # 4. HISTORICAL INSIGHT
        historical_insights = self.insight_synthesizer.extract_historical_insights(
            problem_data,
            previous_results
        )
        insights["historical_insights"] = historical_insights
        
        # 5. CREATIVE INSIGHT
        creative_insights = self.insight_synthesizer.extract_creative_insights(
            problem_data,
            previous_results
        )
        insights["creative_insights"] = creative_insights
        
        # TỔNG HỢP CÁC INSIGHT THÀNH NGUYÊN TẮC
        synthesized_principles = self.insight_synthesizer.synthesize_principles(insights)
        insights["synthesized_principles"] = synthesized_principles
        
        # ĐÁNH GIÁ ĐỘ SÂU INSIGHT
        insight_depth_assessment = self._assess_insight_depth(insights)
        insights["depth_assessment"] = insight_depth_assessment
        
        return insights
    
    # ========== PHƯƠNG THỨC PHỤ TRỢ ==========
    
    def _analyze_sentence_structure(self, text: str) -> Dict:
        """PHÂN TÍCH CẤU TRÚC CÂU TRONG BÀI TOÁN"""
        
        sentences = re.split(r'[.!?]+', text)
        
        structure = {
            "total_sentences": len(sentences),
            "avg_sentence_length": sum(len(s.split()) for s in sentences) / len(sentences) if sentences else 0,
            "has_conditional": any('nếu' in s.lower() or 'nếu... thì' in s.lower() for s in sentences),
            "has_definitions": any('định nghĩa' in s.lower() or 'gọi là' in s.lower() for s in sentences),
            "has_commands": any('tìm' in s.lower() or 'chứng minh' in s.lower() or 'tính' in s.lower() for s in sentences),
            "sentence_types": self._classify_sentence_types(sentences)
        }
        
        return structure
    
    def _calculate_mathematical_density(self, text: str) -> float:
        """TÍNH MẬT ĐỘ TOÁN HỌC (số ký hiệu toán / tổng ký tự)"""
        
        math_symbols = r'[=≠<>≤≥+-×÷√∫∑∏∞π∈⊂∩∪∠∥⊥→⇒⇔∀∃]'
        math_keywords = ['tam giác', 'góc', 'đường', 'hình', 'phương trình', 'hệ', 'căn', 'bậc']
        
        symbol_count = len(re.findall(math_symbols, text))
        
        text_lower = text.lower()
        keyword_count = sum(1 for kw in math_keywords if kw in text_lower)
        
        total_chars = len(text)
        
        if total_chars == 0:
            return 0.0
        
        density = (symbol_count * 5 + keyword_count * 3) / total_chars
        return min(1.0, density)
    
    def _estimate_complexity(self, text: str) -> int:
        """ƯỚC TÍNH ĐỘ PHỨC TẠP (1-10)"""
        
        complexity_score = 0
        
        # Cộng điểm cho các yếu tố phức tạp
        if re.search(r'[≠≤≥]', text):
            complexity_score += 1
        
        if '√' in text:
            complexity_score += 2
        
        if re.search(r'[a-zA-Z]{2,}', text):  # Nhiều biến
            complexity_score += 2
        
        if 'hệ' in text.lower() and 'phương trình' in text.lower():
            complexity_score += 3
        
        if 'chứng minh' in text.lower():
            complexity_score += 2
        
        if 'thỏa mãn' in text.lower() or 'đồng thời' in text.lower():
            complexity_score += 1
        
        return min(10, complexity_score)
    
    def _detect_basic_problem_type(self, text_lower: str) -> str:
        """PHÁT HIỆN LOẠI BÀI CƠ BẢN"""
        
        if 'hệ' in text_lower and 'phương trình' in text_lower:
            return "HỆ_PHƯƠNG_TRÌNH"
        elif 'phương trình' in text_lower:
            return "PHƯƠNG_TRÌNH"
        elif 'bất đẳng thức' in text_lower or 'chứng minh' in text_lower and '≥' in text_lower:
            return "BẤT_ĐẲNG_THỨC"
        elif 'tam giác' in text_lower or 'hình' in text_lower:
            return "HÌNH_HỌC"
        elif 'tìm' in text_lower and 'số' in text_lower:
            return "SỐ_HỌC"
        elif 'tính' in text_lower and 'giá trị' in text_lower:
            return "TÍNH_GIÁ_TRỊ"
        else:
            return "KHÔNG_XÁC_ĐỊNH"
    
    def _extract_important_keywords(self, text: str) -> List[Dict]:
        """TRÍCH XUẤT TỪ KHÓA QUAN TRỌNG"""
        
        # Loại bỏ từ dừng (stop words)
        stop_words = {'và', 'có', 'là', 'để', 'từ', 'theo', 'ta', 'cho', 'biết', 'rằng'}
        
        words = re.findall(r'\b\w+\b', text.lower())
        filtered_words = [w for w in words if w not in stop_words and len(w) > 1]
        
        # Đếm tần suất
        word_freq = defaultdict(int)
        for word in filtered_words:
            word_freq[word] += 1
        
        # Sắp xếp theo tần suất
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        
        # Chọn top keywords
        top_keywords = []
        for word, freq in sorted_words[:10]:  # Top 10
            importance = self._calculate_word_importance(word, freq, len(filtered_words))
            top_keywords.append({
                "word": word,
                "frequency": freq,
                "importance": importance,
                "category": self._categorize_keyword(word)
            })
        
        return top_keywords
    
    def _calculate_word_importance(self, word: str, freq: int, total_words: int) -> float:
        """TÍNH ĐỘ QUAN TRỌNG CỦA TỪ"""
        
        base_importance = freq / total_words if total_words > 0 else 0
        
        # Tăng importance cho từ toán học
        math_words = {
            'phương', 'trình', 'hệ', 'tam', 'giác', 'góc', 'đường',
            'căn', 'bậc', 'nghiệm', 'giải', 'chứng', 'minh'
        }
        
        if word in math_words:
            base_importance *= 2
        
        return min(1.0, base_importance)
    
    def _categorize_keyword(self, word: str) -> str:
        """PHÂN LOẠI TỪ KHÓA"""
        
        math_categories = {
            'phương', 'trình', 'hệ': 'ĐẠI_SỐ',
            'tam', 'giác', 'góc', 'đường', 'hình': 'HÌNH_HỌC',
            'căn', 'bậc': 'CĂN_THỨC',
            'chứng', 'minh': 'CHỨNG_MINH',
            'tìm', 'tính': 'YÊU_CẦU',
            'điều', 'kiện': 'ĐIỀU_KIỆN'
        }
        
        return math_categories.get(word, 'KHÁC')
    
    def _classify_sentence_types(self, sentences: List[str]) -> Dict[str, int]:
        """PHÂN LOẠI KIỂU CÂU"""
        
        types = {
            "STATEMENT": 0,      # Khẳng định
            "QUESTION": 0,       # Câu hỏi
            "COMMAND": 0,        # Mệnh lệnh
            "CONDITIONAL": 0,    # Điều kiện
            "DEFINITION": 0      # Định nghĩa
        }
        
        for sentence in sentences:
            s_lower = sentence.lower().strip()
            
            if not s_lower:
                continue
            
            # Kiểm tra câu hỏi
            if any(q in s_lower for q in ['?', 'tìm', 'tính', 'chứng minh']):
                types["QUESTION"] += 1
            
            # Kiểm tra mệnh lệnh
            elif any(c in s_lower for c in ['hãy', 'vẽ', 'giải']):
                types["COMMAND"] += 1
            
            # Kiểm tra điều kiện
            elif 'nếu' in s_lower or 'khi' in s_lower:
                types["CONDITIONAL"] += 1
            
            # Kiểm tra định nghĩa
            elif any(d in s_lower for d in ['là', 'gọi là', 'định nghĩa']):
                types["DEFINITION"] += 1
            
            else:
                types["STATEMENT"] += 1
        
        return types
    
    def _analyze_pattern_deeply(self, pattern: Dict, problem_text: str) -> Dict:
        """PHÂN TÍCH SÂU MỘT PATTERN"""
        
        pattern_name = pattern.get("pattern_name")
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return {"error": f"Không tìm thấy pattern {pattern_name}"}
        
        deep_analysis = {
            "structural_analysis": self._analyze_pattern_structure(pattern_obj, problem_text),
            "constraint_analysis": self._analyze_pattern_constraints(pattern_obj, problem_text),
            "solution_space_analysis": self._analyze_solution_space(pattern_obj, problem_text),
            "difficulty_breakdown": self._analyze_difficulty_breakdown(pattern_obj),
            "learning_objectives": self._extract_learning_objectives(pattern_obj)
        }
        
        return deep_analysis
    
    def _analyze_pattern_structure(self, pattern: MathPattern, 
                                  problem_text: str) -> Dict:
        """PHÂN TÍCH CẤU TRÚC CỦA PATTERN"""
        
        structure = {
            "core_components": [],
            "optional_components": [],
            "constraint_types": [],
            "dependencies": []
        }
        
        # Phân tích signature phrases
        for phrase in pattern.signature_phrases:
            if phrase in problem_text:
                structure["core_components"].append({
                    "component": phrase,
                    "role": "signature",
                    "present": True
                })
        
        # Phân tích structural patterns
        for struct_pattern in pattern.structural_patterns:
            # Đơn giản hóa: kiểm tra từ khóa
            keywords = struct_pattern.split()
            present_keywords = [kw for kw in keywords if kw in problem_text]
            
            if present_keywords:
                structure["optional_components"].append({
                    "pattern": struct_pattern,
                    "keywords_found": present_keywords,
                    "completeness": len(present_keywords) / len(keywords)
                })
        
        return structure
    
    def _find_subpatterns(self, problem_text: str, 
                         primary_pattern: Optional[Dict]) -> List[Dict]:
        """TÌM CÁC MẪU PHỤ (SUBPATTERNS)"""
        
        subpatterns = []
        
        # Các subpattern phổ biến
        common_subpatterns = [
            {
                "name": "CONTAINS_SQUARE_ROOT",
                "trigger": "√",
                "description": "Bài toán chứa căn thức"
            },
            {
                "name": "CONTAINS_PARAMETER",
                "trigger": "m là",
                "description": "Bài toán chứa tham số"
            },
            {
                "name": "REQUIRES_CONDITION_CHECK",
                "trigger": "điều kiện",
                "description": "Cần kiểm tra điều kiện"
            },
            {
                "name": "MULTIPLE_SOLUTIONS",
                "trigger": "hoặc",
                "description": "Có nhiều nghiệm/hướng giải"
            }
        ]
        
        for subpattern in common_subpatterns:
            if subpattern["trigger"] in problem_text:
                subpatterns.append(subpattern)
        
        return subpatterns
    
    def _analyze_pattern_relationships(self, patterns: List[Dict], 
                                      problem_text: str) -> List[Dict]:
        """PHÂN TÍCH QUAN HỆ GIỮA CÁC PATTERN"""
        
        relationships = []
        
        if len(patterns) < 2:
            return relationships
        
        # Tạo các cặp pattern
        for i in range(len(patterns)):
            for j in range(i + 1, len(patterns)):
                pattern1 = patterns[i]
                pattern2 = patterns[j]
                
                relationship = self._determine_pattern_relationship(
                    pattern1, pattern2, problem_text
                )
                
                if relationship:
                    relationships.append(relationship)
        
        return relationships
    
    def _determine_pattern_relationship(self, pattern1: Dict, pattern2: Dict,
                                       problem_text: str) -> Optional[Dict]:
        """XÁC ĐỊNH QUAN HỆ GIỮA 2 PATTERN"""
        
        # Các loại quan hệ có thể có
        name1 = pattern1["pattern_name"]
        name2 = pattern2["pattern_name"]
        
        # Kiểm tra quan hệ cha-con
        if self._is_parent_child(name1, name2):
            return {
                "pattern1": name1,
                "pattern2": name2,
                "relationship": "PARENT_CHILD",
                "direction": f"{name1} → {name2}",
                "description": f"{name2} là trường hợp đặc biệt của {name1}"
            }
        
        # Kiểm tra quan hệ kế tiếp
        if self._are_sequential(name1, name2, problem_text):
            return {
                "pattern1": name1,
                "pattern2": name2,
                "relationship": "SEQUENTIAL",
                "direction": f"{name1} → {name2}",
                "description": f"Giải {name1} trước, rồi đến {name2}"
            }
        
        # Kiểm tra quan hệ song song
        if self._are_parallel(name1, name2, problem_text):
            return {
                "pattern1": name1,
                "pattern2": name2,
                "relationship": "PARALLEL",
                "direction": "song song",
                "description": f"Có thể giải {name1} và {name2} độc lập"
            }
        
        return None
    
    def _predict_algorithmic_scenarios(self, problem_text: str,
                                     primary_pattern: Dict) -> List[Dict]:
        """DỰ ĐOÁN KỊCH BẢN GIẢI THUẬT"""
        
        pattern_name = primary_pattern["pattern_name"]
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return []
        
        scenarios = []
        
        # Lấy các kịch bản từ pattern
        for pred_chain in pattern_obj.prediction_chains:
            scenario = {
                "name": pred_chain.name,
                "type": "ALGORITHMIC",
                "steps": pred_chain.solution_steps,
                "applicability": self._assess_applicability(pred_chain, problem_text),
                "complexity": self._estimate_scenario_complexity(pred_chain),
                "elegance": self._assess_elegance(pred_chain)
            }
            scenarios.append(scenario)
        
        return scenarios
    
    def _predict_error_scenarios(self, problem_text: str,
                               primary_pattern: Dict) -> List[Dict]:
        """DỰ ĐOÁN KỊCH BẢN LỖI"""
        
        pattern_name = primary_pattern["pattern_name"]
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return []
        
        error_scenarios = []
        
        # Tổng hợp các lỗi thường gặp từ các prediction chain
        all_errors = set()
        for pred_chain in pattern_obj.prediction_chains:
            all_errors.update(pred_chain.common_errors)
        
        for error in all_errors:
            error_scenario = {
                "error_type": self._classify_error_type(error),
                "description": error,
                "probability": self._estimate_error_probability(error, problem_text),
                "severity": self._assess_error_severity(error),
                "prevention": self._suggest_error_prevention(error),
                "recovery": self._suggest_error_recovery(error)
            }
            error_scenarios.append(error_scenario)
        
        # Sắp xếp theo xác suất cao nhất
        error_scenarios.sort(key=lambda x: x["probability"], reverse=True)
        
        return error_scenarios
    
    def _predict_optimization_scenarios(self, problem_text: str,
                                      primary_pattern: Dict) -> List[Dict]:
        """DỰ ĐOÁN KỊCH BẢN TỐI ƯU"""
        
        pattern_name = primary_pattern["pattern_name"]
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return []
        
        optimization_scenarios = []
        
        # Tổng hợp các biến thể tối ưu
        all_variations = set()
        for pred_chain in pattern_obj.prediction_chains:
            all_variations.update(pred_chain.elegant_variations)
        
        for variation in all_variations:
            opt_scenario = {
                "variation_type": self._classify_variation_type(variation),
                "description": variation,
                "improvement_potential": self._estimate_improvement_potential(variation),
                "implementation_difficulty": self._assess_implementation_difficulty(variation),
                "when_to_use": self._suggest_when_to_use(variation)
            }
            optimization_scenarios.append(opt_scenario)
        
        return optimization_scenarios
    
    def _predict_extension_scenarios(self, problem_text: str,
                                   primary_pattern: Dict) -> List[Dict]:
        """DỰ ĐOÁN KỊCH BẢN MỞ RỘNG"""
        
        pattern_name = primary_pattern["pattern_name"]
        
        extension_scenarios = [
            {
                "extension_type": "GENERALIZATION",
                "description": f"Mở rộng {pattern_name} cho trường hợp tổng quát",
                "mathematical_value": "Cao",
                "pedagogical_value": "Trung bình"
            },
            {
                "extension_type": "APPLICATION",
                "description": f"Ứng dụng {pattern_name} trong bài toán thực tế",
                "mathematical_value": "Trung bình",
                "pedagogical_value": "Cao"
            },
            {
                "extension_type": "CONNECTION",
                "description": f"Kết nối {pattern_name} với kiến thức khác",
                "mathematical_value": "Cao",
                "pedagogical_value": "Cao"
            }
        ]
        
        return extension_scenarios
    
    def _calculate_multi_layer_confidence(self, *scenario_layers) -> Dict:
        """TÍNH ĐỘ TIN CẬY ĐA LỚP"""
        
        confidence_scores = {}
        
        for i, layer in enumerate(scenario_layers):
            if layer:
                # Độ tin cậy dựa trên số lượng scenario và chất lượng
                quantity_score = min(len(layer) / 5, 1.0)
                
                # Ước tính chất lượng trung bình
                if "probability" in layer[0]:
                    quality_score = sum(s.get("probability", 0) for s in layer) / len(layer)
                else:
                    quality_score = 0.7  # Mặc định
                
                confidence_scores[f"layer_{i+1}"] = {
                    "quantity_score": quantity_score,
                    "quality_score": quality_score,
                    "combined_score": (quantity_score + quality_score) / 2
                }
        
        # Tổng hợp
        if confidence_scores:
            avg_combined = sum(v["combined_score"] for v in confidence_scores.values()) / len(confidence_scores)
        else:
            avg_combined = 0.5
        
        confidence_scores["overall_confidence"] = avg_combined
        
        return confidence_scores
    
    def _select_primary_scenario(self, algorithmic_scenarios: List[Dict]) -> Optional[Dict]:
        """CHỌN KỊCH BẢN CHÍNH"""
        
        if not algorithmic_scenarios:
            return None
        
        # Đánh giá theo multiple criteria
        evaluated = []
        for scenario in algorithmic_scenarios:
            score = 0
            
            # Độ phù hợp
            score += scenario.get("applicability", 0.5) * 0.4
            
            # Độ đơn giản (nghịch đảo của complexity)
            complexity = scenario.get("complexity", 0.5)
            score += (1 - complexity) * 0.3
            
            # Độ thanh lịch
            score += scenario.get("elegance", 0.5) * 0.3
            
            evaluated.append((scenario, score))
        
        # Chọn scenario có điểm cao nhất
        evaluated.sort(key=lambda x: x[1], reverse=True)
        
        primary = evaluated[0][0] if evaluated else None
        if primary:
            primary["selection_score"] = evaluated[0][1]
        
        return primary
    
    def _assess_applicability(self, pred_chain: ScenarioPrediction,
                            problem_text: str) -> float:
        """ĐÁNH GIÁ ĐỘ PHÙ HỢP CỦA KỊCH BẢN"""
        
        # Kiểm tra trigger patterns
        triggers_found = 0
        for trigger in pred_chain.trigger_patterns:
            if trigger.lower() in problem_text.lower():
                triggers_found += 1
        
        applicability = triggers_found / len(pred_chain.trigger_patterns) if pred_chain.trigger_patterns else 0.5
        
        # Điều chỉnh dựa trên probability của scenario
        applicability *= pred_chain.probability
        
        return min(1.0, applicability)
    
    def _estimate_scenario_complexity(self, pred_chain: ScenarioPrediction) -> float:
        """ƯỚC TÍNH ĐỘ PHỨC TẠP CỦA KỊCH BẢN"""
        
        # Dựa trên số bước và độ dài trung bình của bước
        total_steps = len(pred_chain.solution_steps)
        avg_step_length = sum(len(step) for step in pred_chain.solution_steps) / total_steps if total_steps > 0 else 0
        
        # Chuẩn hóa về 0-1
        step_complexity = min(total_steps / 10, 1.0)
        length_complexity = min(avg_step_length / 100, 1.0)
        
        return (step_complexity + length_complexity) / 2
    
    def _assess_elegance(self, pred_chain: ScenarioPrediction) -> float:
        """ĐÁNH GIÁ ĐỘ THANH LỊCH (ELEGANCE)"""
        
        # Dựa trên số bước (ít bước hơn thường thanh lịch hơn)
        total_steps = len(pred_chain.solution_steps)
        step_elegance = max(0, 1 - (total_steps / 15))
        
        # Dựa trên sự hiện diện của elegant variations
        variations_elegance = min(len(pred_chain.elegant_variations) * 0.2, 1.0)
        
        return (step_elegance + variations_elegance) / 2
    
    def _classify_error_type(self, error_description: str) -> str:
        """PHÂN LOẠI LOẠI LỖI"""
        
        error_lower = error_description.lower()
        
        if any(word in error_lower for word in ['quên', 'thiếu', 'không', 'chưa']):
            return "OMISSION"  # Thiếu sót
        
        if any(word in error_lower for word in ['sai', 'nhầm', 'lẫn']):
            return "MISAPPLICATION"  # Áp dụng sai
        
        if any(word in error_lower for word in ['tính toán', 'tính']):
            return "COMPUTATIONAL"  # Tính toán
        
        if any(word in error_lower for word in ['logic', 'suy luận']):
            return "LOGICAL"  # Logic
        
        return "GENERAL"
    
    def _estimate_error_probability(self, error_description: str,
                                  problem_text: str) -> float:
        """ƯỚC TÍNH XÁC SUẤT LỖI"""
        
        # Base probability từ kinh nghiệm
        base_probabilities = {
            "OMISSION": 0.6,
            "MISAPPLICATION": 0.4,
            "COMPUTATIONAL": 0.3,
            "LOGICAL": 0.2,
            "GENERAL": 0.1
        }
        
        error_type = self._classify_error_type(error_description)
        base_prob = base_probabilities.get(error_type, 0.1)
        
        # Điều chỉnh dựa trên độ phức tạp của bài
        complexity = self._estimate_complexity(problem_text) / 10
        adjusted_prob = base_prob * (0.5 + complexity)
        
        return min(1.0, adjusted_prob)
    
    def _assess_error_severity(self, error_description: str) -> str:
        """ĐÁNH GIÁ MỨC ĐỘ NGHIÊM TRỌNG CỦA LỖI"""
        
        error_lower = error_description.lower()
        
        if any(severe in error_lower for severe in ['quên điều kiện', 'sai công thức cơ bản', 'nhầm định lý']):
            return "HIGH"
        
        if any(moderate in error_lower for moderate in ['tính toán sai', 'thiếu bước nhỏ', 'không kiểm tra']):
            return "MEDIUM"
        
        return "LOW"
    
    def _suggest_error_prevention(self, error_description: str) -> str:
        """ĐỀ XUẤT PHÒNG TRÁNH LỖI"""
        
        error_type = self._classify_error_type(error_description)
        
        suggestions = {
            "OMISSION": "Luôn làm checklist trước khi nộp bài",
            "MISAPPLICATION": "Kiểm tra điều kiện áp dụng công thức/định lý",
            "COMPUTATIONAL": "Tính lại ít nhất 2 lần, kiểm tra bằng máy tính",
            "LOGICAL": "Vẽ sơ đồ logic, kiểm tra từng bước suy luận",
            "GENERAL": "Đọc kỹ đề, gạch chân từ khóa quan trọng"
        }
        
        return suggestions.get(error_type, "Kiểm tra lại toàn bộ bài làm")
    
    def _suggest_error_recovery(self, error_description: str) -> str:
        """ĐỀ XUẤT KHẮC PHỤC LỖI"""
        
        error_type = self._classify_error_type(error_description)
        
        recovery = {
            "OMISSION": "Quay lại bước bị thiếu và bổ sung",
            "MISAPPLICATION": "Xóa phần sai, áp dụng lại đúng công thức",
            "COMPUTATIONAL": "Tính lại từ đầu với sự cẩn thận hơn",
            "LOGICAL": "Xây dựng lại chuỗi logic từ đầu",
            "GENERAL": "Xem xét lại toàn bộ cách tiếp cận"
        }
        
        return recovery.get(error_type, "Làm lại bài từ đầu")
    
    def _classify_variation_type(self, variation: str) -> str:
        """PHÂN LOẠI LOẠI BIẾN THỂ"""
        
        variation_lower = variation.lower()
        
        if any(word in variation_lower for word in ['ngắn', 'nhanh', 'trực tiếp']):
            return "SHORTCUT"
        
        if any(word in variation_lower for word in ['sáng tạo', 'mới', 'độc đáo']):
            return "CREATIVE"
        
        if any(word in variation_lower for word in ['tổng quát', 'khái quát']):
            return "GENERALIZATION"
        
        if any(word in variation_lower for word in ['đẹp', 'thanh lịch', 'elegant']):
            return "ELEGANT"
        
        return "ALTERNATIVE"
    
    def _estimate_improvement_potential(self, variation: str) -> float:
        """ƯỚC TÍNH TIỀM NĂNG CẢI THIỆN"""
        
        variation_type = self._classify_variation_type(variation)
        
        potentials = {
            "SHORTCUT": 0.8,      # Giảm thời gian đáng kể
            "CREATIVE": 0.6,      # Cách nhìn mới
            "GENERALIZATION": 0.7, # Hiểu sâu hơn
            "ELEGANT": 0.5,       # Trình bày đẹp
            "ALTERNATIVE": 0.4    # Cách khác
        }
        
        return potentials.get(variation_type, 0.3)
    
    def _assess_implementation_difficulty(self, variation: str) -> str:
        """ĐÁNH GIÁ ĐỘ KHÓ TRIỂN KHAI"""
        
        variation_type = self._classify_variation_type(variation)
        
        difficulties = {
            "SHORTCUT": "TRUNG_BÌNH",      # Cần insight
            "CREATIVE": "CAO",             # Cần sáng tạo
            "GENERALIZATION": "CAO",       # Cần tư duy trừu tượng
            "ELEGANT": "THẤP",             # Chủ yếu là trình bày
            "ALTERNATIVE": "TRUNG_BÌNH"    # Cách khác không khó
        }
        
        return difficulties.get(variation_type, "TRUNG_BÌNH")
    
    def _suggest_when_to_use(self, variation: str) -> str:
        """ĐỀ XUẤT KHI NÀO NÊN DÙNG"""
        
        variation_type = self._classify_variation_type(variation)
        
        suggestions = {
            "SHORTCUT": "Khi cần giải nhanh trong thi cử",
            "CREATIVE": "Khi muốn phát triển tư duy sáng tạo",
            "GENERALIZATION": "Khi học để hiểu bản chất",
            "ELEGANT": "Khi trình bày bài mẫu, bài giảng",
            "ALTERNATIVE": "Khi cách chính gặp khó khăn"
        }
        
        return suggestions.get(variation_type, "Tùy trường hợp")
    
    def _analyze_chain_tightness(self, logic_chain: ChainAnalysis) -> Dict:
        """PHÂN TÍCH ĐỘ CHẶT CHẼ CỦA CHUỖI LOGIC"""
        
        connection_strengths = logic_chain.connection_strengths
        
        if not connection_strengths:
            return {
                "average_strength": 0,
                "tightness_level": "LOOSE",
                "weakest_link": None,
                "tightness_score": 0
            }
        
        avg_strength = sum(connection_strengths) / len(connection_strengths)
        
        # Xác định mức độ chặt chẽ
        if avg_strength >= 0.8:
            tightness_level = "VERY_TIGHT"
        elif avg_strength >= 0.6:
            tightness_level = "TIGHT"
        elif avg_strength >= 0.4:
            tightness_level = "MODERATE"
        else:
            tightness_level = "LOOSE"
        
        # Tìm weakest link
        weakest_link_idx = connection_strengths.index(min(connection_strengths))
        weakest_link = logic_chain.weakest_links[weakest_link_idx] if weakest_link_idx < len(logic_chain.weakest_links) else None
        
        tightness_score = avg_strength * 100
        
        return {
            "average_strength": avg_strength,
            "tightness_level": tightness_level,
            "weakest_link": weakest_link,
            "tightness_score": tightness_score
        }
    
    def _detect_hidden_logical_gaps(self, logic_chain: ChainAnalysis,
                                   pattern_recognition: Dict) -> List[Dict]:
        """PHÁT HIỆN LỖ HỔNG LOGIC ẨN"""
        
        hidden_gaps = []
        
        # Kiểm tra các loại lỗ hổng ẩn
        gap_types = [
            self._check_assumption_gaps(logic_chain),
            self._check_inference_gaps(logic_chain),
            self._check_completeness_gaps(logic_chain, pattern_recognition),
            self._check_consistency_gaps(logic_chain)
        ]
        
        for gap_list in gap_types:
            if gap_list:
                hidden_gaps.extend(gap_list)
        
        return hidden_gaps
    
    def _check_assumption_gaps(self, logic_chain: ChainAnalysis) -> List[Dict]:
        """KIỂM TRA LỖ HỔNG VỀ GIẢ ĐỊNH KHÔNG NÊU RÕ"""
        
        gaps = []
        
        for i, step in enumerate(logic_chain.steps):
            assumptions = step.assumptions_made
            if assumptions:
                # Kiểm tra xem giả định có được chứng minh không
                for assumption in assumptions:
                    # Tìm trong các bước trước có chứng minh giả định này không
                    proven = False
                    for prev_step in logic_chain.steps[:i]:
                        if assumption in prev_step.cleaned_content:
                            proven = True
                            break
                    
                    if not proven:
                        gaps.append({
                            "type": "UNPROVEN_ASSUMPTION",
                            "location": f"Bước {step.step_number}",
                            "assumption": assumption,
                            "severity": "MEDIUM",
                            "suggestion": f"Cần chứng minh hoặc nêu rõ: '{assumption}'"
                        })
        
        return gaps
    
    def _check_inference_gaps(self, logic_chain: ChainAnalysis) -> List[Dict]:
        """KIỂM TRA LỖ HỔNG SUY LUẬN"""
        
        gaps = []
        
        for i in range(len(logic_chain.steps) - 1):
            current_step = logic_chain.steps[i]
            next_step = logic_chain.steps[i + 1]
            
            # Kiểm tra xem có logical connector không
            connectors_current = current_step.logical_connectors
            connectors_next = next_step.logical_connectors
            
            if not connectors_current and not connectors_next:
                # Không có từ nối logic - có thể là lỗ hổng
                gaps.append({
                    "type": "MISSING_LOGICAL_CONNECTOR",
                    "between": f"Bước {current_step.step_number} và {next_step.step_number}",
                    "severity": "LOW",
                    "suggestion": "Thêm từ nối logic như 'vì... nên...', 'do đó...'"
                })
        
        return gaps
    
    def _check_completeness_gaps(self, logic_chain: ChainAnalysis,
                                pattern_recognition: Dict) -> List[Dict]:
        """KIỂM TRA LỖ HỔNG ĐỘ ĐỦ DỰA TRÊN PATTERN"""
        
        gaps = []
        
        primary_pattern = pattern_recognition.get("primary_pattern")
        if not primary_pattern:
            return gaps
        
        pattern_name = primary_pattern.get("pattern_name")
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return gaps
        
        # Kiểm tra checklist của pattern
        checklist = pattern_obj.completeness_checklist.get("BẮT_BUỘC", [])
        
        solution_text = " ".join(step.cleaned_content for step in logic_chain.steps)
        
        for item in checklist:
            if not self._check_item_in_solution(item, solution_text):
                gaps.append({
                    "type": "PATTERN_COMPLETENESS_GAP",
                    "missing_item": item,
                    "severity": "HIGH",
                    "suggestion": f"Cần bổ sung: {item}"
                })
        
        return gaps
    
    def _check_consistency_gaps(self, logic_chain: ChainAnalysis) -> List[Dict]:
        """KIỂM TRA LỖ HỔNG TÍNH NHẤT QUÁN"""
        
        gaps = []
        
        # Kiểm tra tính nhất quán của biến
        variable_usage = {}
        
        for step in logic_chain.steps:
            variables = step.variables_involved
            
            for var in variables:
                if var not in variable_usage:
                    variable_usage[var] = {
                        "first_used": step.step_number,
                        "last_used": step.step_number,
                        "count": 1
                    }
                else:
                    variable_usage[var]["last_used"] = step.step_number
                    variable_usage[var]["count"] += 1
        
        # Phát hiện biến chỉ dùng 1 lần (có thể là lỗi)
        for var, usage in variable_usage.items():
            if usage["count"] == 1:
                gaps.append({
                    "type": "SINGLE_USE_VARIABLE",
                    "variable": var,
                    "location": f"Bước {usage['first_used']}",
                    "severity": "LOW",
                    "suggestion": f"Kiểm tra biến '{var}' - có thể không cần thiết hoặc cần sử dụng thêm"
                })
        
        return gaps
    
    def _assess_chain_quality(self, logic_chain: ChainAnalysis,
                             tightness_analysis: Dict) -> Dict:
        """ĐÁNH GIÁ CHẤT LƯỢNG CHUỖI LOGIC"""
        
        # Các tiêu chí đánh giá
        criteria = {
            "COHERENCE": tightness_analysis.get("tightness_score", 0) / 100,
            "COMPLETENESS": self._calculate_chain_completeness(logic_chain),
            "CLARITY": self._calculate_chain_clarity(logic_chain),
            "EFFICIENCY": self._calculate_chain_efficiency(logic_chain),
            "RIGOR": self._calculate_chain_rigor(logic_chain)
        }
        
        # Tính điểm tổng hợp
        weights = {
            "COHERENCE": 0.25,
            "COMPLETENESS": 0.25,
            "CLARITY": 0.20,
            "EFFICIENCY": 0.15,
            "RIGOR": 0.15
        }
        
        weighted_score = sum(criteria[crit] * weights[crit] for crit in criteria)
        overall_score = weighted_score * 100
        
        # Xác định mức chất lượng
        if overall_score >= 90:
            quality_level = "EXCELLENT"
        elif overall_score >= 75:
            quality_level = "GOOD"
        elif overall_score >= 60:
            quality_level = "ADEQUATE"
        elif overall_score >= 40:
            quality_level = "NEEDS_IMPROVEMENT"
        else:
            quality_level = "POOR"
        
        return {
            "criteria_scores": criteria,
            "weights": weights,
            "overall_score": overall_score,
            "quality_level": quality_level,
            "strengths": self._identify_chain_strengths(criteria),
            "weaknesses": self._identify_chain_weaknesses(criteria)
        }
    
    def _calculate_chain_completeness(self, logic_chain: ChainAnalysis) -> float:
        """TÍNH ĐIỂM ĐỘ ĐỦ CỦA CHUỖI"""
        
        total_steps = len(logic_chain.steps)
        if total_steps == 0:
            return 0.0
        
        # Đếm số bước có completeness_status là COMPLETE
        complete_steps = sum(1 for step in logic_chain.steps 
                           if step.completeness_status == "COMPLETE")
        
        return complete_steps / total_steps
    
    def _calculate_chain_clarity(self, logic_chain: ChainAnalysis) -> float:
        """TÍNH ĐIỂM ĐỘ RÕ RÀNG"""
        
        total_steps = len(logic_chain.steps)
        if total_steps == 0:
            return 0.0
        
        clarity_scores = []
        
        for step in logic_chain.steps:
            step_clarity = 0.0
            
            # Có logical connectors
            if step.logical_connectors:
                step_clarity += 0.3
            
            # Độ dài vừa phải (không quá dài, không quá ngắn)
            content_length = len(step.cleaned_content)
            if 20 <= content_length <= 150:
                step_clarity += 0.4
            elif content_length < 20:
                step_clarity += 0.2
            else:
                step_clarity += 0.1
            
            # Không có potential issues
            if not step.potential_issues:
                step_clarity += 0.3
            
            clarity_scores.append(min(1.0, step_clarity))
        
        return sum(clarity_scores) / total_steps if clarity_scores else 0.0
    
    def _calculate_chain_efficiency(self, logic_chain: ChainAnalysis) -> float:
        """TÍNH ĐIỂM HIỆU QUẢ"""
        
        total_steps = len(logic_chain.steps)
        if total_steps == 0:
            return 0.0
        
        # Số bước tối ưu cho loại bài này (ước tính)
        # Giả sử bài toán trung bình cần 5-8 bước
        if total_steps <= 5:
            # Quá ít bước - có thể bỏ sót
            efficiency = 0.6
        elif 5 < total_steps <= 10:
            # Tối ưu
            efficiency = 0.9
        elif 10 < total_steps <= 15:
            # Hơi dài
            efficiency = 0.7
        else:
            # Quá dài
            efficiency = 0.4
        
        return efficiency
    
    def _calculate_chain_rigor(self, logic_chain: ChainAnalysis) -> float:
        """TÍNH ĐIỂM ĐỘ CHẶT CHẼ (RIGOR)"""
        
        total_steps = len(logic_chain.steps)
        if total_steps == 0:
            return 0.0
        
        rigor_scores = []
        
        for step in logic_chain.steps:
            step_rigor = 0.0
            
            # Có mathematical operations rõ ràng
            if step.mathematical_operations:
                step_rigor += 0.4
            
            # Có assumptions được nêu rõ
            if step.assumptions_made:
                step_rigor += 0.3
            
            # Có variables được xác định rõ
            if step.variables_involved:
                step_rigor += 0.3
            
            rigor_scores.append(min(1.0, step_rigor))
        
        return sum(rigor_scores) / total_steps if rigor_scores else 0.0
    
    def _identify_chain_strengths(self, criteria_scores: Dict) -> List[str]:
        """XÁC ĐỊNH ĐIỂM MẠNH CỦA CHUỖI"""
        
        strengths = []
        threshold = 0.7
        
        for criterion, score in criteria_scores.items():
            if score >= threshold:
                strength_map = {
                    "COHERENCE": "Chuỗi logic mạch lạc, kết nối tốt",
                    "COMPLETENESS": "Đầy đủ các bước cần thiết",
                    "CLARITY": "Trình bày rõ ràng, dễ hiểu",
                    "EFFICIENCY": "Số bước tối ưu, không thừa không thiếu",
                    "RIGOR": "Chặt chẽ, có cơ sở toán học rõ ràng"
                }
                strengths.append(strength_map.get(criterion, criterion))
        
        return strengths
    
    def _identify_chain_weaknesses(self, criteria_scores: Dict) -> List[str]:
        """XÁC ĐỊNH ĐIỂM YẾU CỦA CHUỖI"""
        
        weaknesses = []
        threshold = 0.5
        
        for criterion, score in criteria_scores.items():
            if score < threshold:
                weakness_map = {
                    "COHERENCE": "Thiếu kết nối logic giữa các bước",
                    "COMPLETENESS": "Thiếu một số bước quan trọng",
                    "CLARITY": "Trình bày chưa rõ ràng",
                    "EFFICIENCY": "Quá dài hoặc quá ngắn",
                    "RIGOR": "Thiếu cơ sở toán học, lập luận chưa chặt"
                }
                weaknesses.append(weakness_map.get(criterion, criterion))
        
        return weaknesses
    
    def _basic_completeness_audit(self, solution_text: str) -> Dict:
        """KIỂM TRA ĐỘ ĐỦ CƠ BẢN"""
        
        audit_items = [
            {
                "item": "Có lời giải",
                "check": lambda text: len(text.strip()) > 10,
                "weight": 0.2
            },
            {
                "item": "Có kết luận/rút ra kết quả",
                "check": lambda text: any(kw in text.lower() for kw in ['vậy', 'kết luận', 'đáp số']),
                "weight": 0.3
            },
            {
                "item": "Có các bước giải rõ ràng",
                "check": lambda text: len(re.findall(r'bước|\d+\)|\d+\.', text.lower())) >= 2,
                "weight": 0.3
            },
            {
                "item": "Có giải thích/suy luận",
                "check": lambda text: any(kw in text.lower() for kw in ['vì', 'do', 'nên', 'suy ra']),
                "weight": 0.2
            }
        ]
        
        passed_items = []
        failed_items = []
        total_score = 0
        max_score = 0
        
        for item in audit_items:
            if item["check"](solution_text):
                passed_items.append(item["item"])
                total_score += item["weight"]
            else:
                failed_items.append(item["item"])
            
            max_score += item["weight"]
        
        completeness_score = (total_score / max_score * 100) if max_score > 0 else 0
        
        return {
            "passed_items": passed_items,
            "failed_items": failed_items,
            "completeness_score": completeness_score,
            "completeness_level": self._determine_basic_completeness_level(completeness_score)
        }
    
    def _pattern_based_completeness_audit(self, solution_text: str,
                                         primary_pattern: Dict) -> Dict:
        """KIỂM TRA ĐỘ ĐỦ DỰA TRÊN PATTERN"""
        
        pattern_name = primary_pattern.get("pattern_name")
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return {"error": f"Không tìm thấy pattern {pattern_name}"}
        
        context = {
            "solution_text": solution_text,
            "pattern_name": pattern_name
        }
        
        completeness_result = self.reflex_chain.activate_wrinkle(
            MathematicalWrinkle.COMPLETENESS,
            context
        )
        
        if completeness_result["status"] != "ACTIVATED":
            return {"error": "Không thể kiểm tra độ đủ theo pattern"}
        
        return completeness_result["analysis_result"]
    
    def _logic_based_completeness_audit(self, logic_chain: ChainAnalysis) -> Dict:
        """KIỂM TRA ĐỘ ĐỦ DỰA TRÊN LOGIC"""
        
        audit_results = {
            "missing_premises": [],
            "unverified_conclusions": [],
            "logical_leaps": [],
            "consistency_issues": [],
            "logic_completeness_score": 0
        }
        
        # Kiểm tra từng bước
        for i, step in enumerate(logic_chain.steps):
            # Kiểm tra assumptions có được support không
            for assumption in step.assumptions_made:
                # Tìm trong các bước trước có support assumption này không
                supported = False
                for prev_step in logic_chain.steps[:i]:
                    if assumption in prev_step.cleaned_content:
                        supported = True
                        break
                
                if not supported:
                    audit_results["missing_premises"].append({
                        "step": step.step_number,
                        "assumption": assumption
                    })
        
        # Tính điểm
        total_checks = sum(len(v) for k, v in audit_results.items() if k != "logic_completeness_score")
        audit_results["logic_completeness_score"] = max(0, 100 - total_checks * 10)
        
        return audit_results
    
    def _context_based_completeness_audit(self, solution_text: str,
                                         pattern_recognition: Dict) -> Dict:
        """KIỂM TRA ĐỘ ĐỦ DỰA TRÊN NGỮ CẢNH"""
        
        context_audit = {
            "contextual_fit": self._assess_contextual_fit(solution_text, pattern_recognition),
            "practical_completeness": self._assess_practical_completeness(solution_text),
            "educational_value": self._assess_educational_value(solution_text),
            "context_completeness_score": 0
        }
        
        # Tính điểm dựa trên các đánh giá
        scores = [
            context_audit["contextual_fit"].get("score", 0),
            context_audit["practical_completeness"].get("score", 0),
            context_audit["educational_value"].get("score", 0)
        ]
        
        context_audit["context_completeness_score"] = sum(scores) / len(scores) if scores else 0
        
        return context_audit
    
    def _assess_contextual_fit(self, solution_text: str,
                              pattern_recognition: Dict) -> Dict:
        """ĐÁNH GIÁ ĐỘ PHÙ HỢP VỚI NGỮ CẢNH"""
        
        primary_pattern = pattern_recognition.get("primary_pattern")
        if not primary_pattern:
            return {"score": 50, "reason": "Không có pattern chính"}
        
        pattern_name = primary_pattern["pattern_name"]
        pattern_obj = self.reflex_chain._find_pattern(pattern_name)
        
        if not pattern_obj:
            return {"score": 50, "reason": f"Không tìm thấy pattern {pattern_name}"}
        
        # Kiểm tra xem solution có sử dụng các phương pháp của pattern không
        used_methods = []
        
        for pred_chain in pattern_obj.prediction_chains:
            # Kiểm tra xem có từ khóa của prediction chain trong solution không
            chain_keywords = " ".join(pred_chain.solution_steps).lower()
            if any(keyword in solution_text.lower() for keyword in chain_keywords.split()[:5]):
                used_methods.append(pred_chain.name)
        
        if used_methods:
            return {
                "score": 80,
                "reason": f"Sử dụng phương pháp phù hợp: {', '.join(used_methods)}",
                "used_methods": used_methods
            }
        else:
            return {
                "score": 40,
                "reason": "Không sử dụng phương pháp tối ưu cho pattern này",
                "suggestion": f"Nên xem xét các phương pháp của pattern {pattern_name}"
            }
    
    def _assess_practical_completeness(self, solution_text: str) -> Dict:
        """ĐÁNH GIÁ ĐỘ ĐỦ THỰC TẾ"""
        
        practical_indicators = {
            "has_units": bool(re.search(r'[kmcmkg°]', solution_text)),
            "has_real_world_context": bool(re.search(r'quãng đường|vận tốc|thời gian|diện tích', solution_text.lower())),
            "has_practical_check": bool(re.search(r'kiểm tra|thử lại|hợp lý', solution_text.lower())),
            "has_interpretation": bool(re.search(r'ý nghĩa|nghĩa là|do đó', solution_text.lower()))
        }
        
        score = sum(1 for value in practical_indicators.values() if value) / len(practical_indicators) * 100
        
        return {
            "score": score,
            "indicators": practical_indicators,
            "assessment": "Độ đủ thực tế trung bình" if 40 <= score <= 70 else 
                         "Độ đủ thực tế cao" if score > 70 else "Độ đủ thực tế thấp"
        }
    
    def _assess_educational_value(self, solution_text: str) -> Dict:
        """ĐÁNH GIÁ GIÁ TRỊ GIÁO DỤC"""
        
        educational_indicators = {
            "shows_multiple_methods": len(re.findall(r'cách|phương pháp', solution_text.lower())) >= 2,
            "explains_concepts": bool(re.search(r'vì|do|bởi vì|theo định lý|theo tính chất', solution_text.lower())),
            "connects_to_previous": bool(re.search(r'như đã biết|tương tự|từ bài trước', solution_text.lower())),
            "generalizes": bool(re.search(r'tổng quát|nói chung|trường hợp', solution_text.lower())),
            "shows_insight": bool(re.search(r'nhận xét|chú ý|lưu ý|insight', solution_text.lower()))
        }
        
        score = sum(1 for value in educational_indicators.values() if value) / len(educational_indicators) * 100
        
        return {
            "score": score,
            "indicators": educational_indicators,
            "assessment": "Giá trị giáo dục trung bình" if 40 <= score <= 70 else 
                         "Giá trị giáo dục cao" if score > 70 else "Giá trị giáo dục thấp"
        }
    
    def _calculate_overall_completeness_score(self, audit_results: Dict) -> float:
        """TÍNH ĐIỂM ĐỘ ĐỦ TỔNG THỂ"""
        
        scores = []
        weights = {
            "basic_audit": 0.3,
            "pattern_audit": 0.4,
            "logic_audit": 0.2,
            "context_audit": 0.1
        }
        
        for audit_type, weight in weights.items():
            if audit_type in audit_results:
                result = audit_results[audit_type]
                if "completeness_score" in result:
                    scores.append(result["completeness_score"] * weight)
                elif "logic_completeness_score" in result:
                    scores.append(result["logic_completeness_score"] * weight)
                elif "context_completeness_score" in result:
                    scores.append(result["context_completeness_score"] * weight)
        
        return sum(scores) / sum(weights.values()) if scores else 0.0
    
    def _determine_completeness_level(self, score: float) -> str:
        """XÁC ĐỊNH MỨC ĐỘ ĐỦ"""
        
        if score >= 90:
            return "COMPLETE"
        elif score >= 75:
            return "MOSTLY_COMPLETE"
        elif score >= 60:
            return "PARTIALLY_COMPLETE"
        elif score >= 40:
            return "INCOMPLETE"
        else:
            return "VERY_INCOMPLETE"
    
    def _determine_basic_completeness_level(self, score: float) -> str:
        """XÁC ĐỊNH MỨC ĐỘ ĐỦ CƠ BẢN"""
        
        if score >= 80:
            return "GOOD"
        elif score >= 60:
            return "ADEQUATE"
        elif score >= 40:
            return "NEEDS_IMPROVEMENT"
        else:
            return "POOR"
    
    def _calculate_optimization_potential(self, current_path: Dict,
                                         optimal_path: Dict) -> Dict:
        """TÍNH TIỀM NĂNG TỐI ƯU"""
        
        if not current_path or not optimal_path:
            return {"score": 0, "level": "LOW"}
        
        # So sánh các chỉ số
        current_metrics = current_path.get("metrics", {})
        optimal_metrics = optimal_path.get("metrics", {})
        
        improvements = {}
        
        for metric in ["length", "clarity", "efficiency", "elegance"]:
            if metric in current_metrics and metric in optimal_metrics:
                current_val = current_metrics[metric]
                optimal_val = optimal_metrics[metric]
                
                if current_val > 0:
                    improvement = ((optimal_val - current_val) / current_val) * 100
                    improvements[metric] = improvement
        
        # Tính điểm tiềm năng tổng hợp
        if improvements:
            avg_improvement = sum(improvements.values()) / len(improvements)
        else:
            avg_improvement = 0
        
        # Xác định mức độ tiềm năng
        if avg_improvement >= 30:
            level = "HIGH"
        elif avg_improvement >= 15:
            level = "MEDIUM"
        else:
            level = "LOW"
        
        return {
            "score": avg_improvement,
            "level": level,
            "improvements_by_metric": improvements
        }
    
    def _assess_insight_depth(self, insights: Dict) -> Dict:
        """ĐÁNH GIÁ ĐỘ SÂU CỦA INSIGHT"""
        
        depth_scores = {}
        
        for insight_type, insight_list in insights.items():
            if insight_type.endswith("_insights") and isinstance(insight_list, list):
                # Tính độ sâu dựa trên số lượng và chất lượng insight
                quantity_score = min(len(insight_list) / 5, 1.0)
                
                # Ước tính chất lượng trung bình (giả sử)
                quality_score = 0.7  # Có thể tính chi tiết hơn
                
                depth_scores[insight_type] = {
                    "quantity": quantity_score,
                    "quality": quality_score,
                    "depth_score": (quantity_score + quality_score) / 2 * 100
                }
        
        # Tính tổng hợp
        if depth_scores:
            avg_depth = sum(score["depth_score"] for score in depth_scores.values()) / len(depth_scores)
        else:
            avg_depth = 0
        
        # Xác định mức độ sâu
        if avg_depth >= 80:
            depth_level = "DEEP"
        elif avg_depth >= 60:
            depth_level = "MODERATE"
        elif avg_depth >= 40:
            depth_level = "SURFACE"
        else:
            depth_level = "SHALLOW"
        
        return {
            "depth_scores_by_type": depth_scores,
            "average_depth_score": avg_depth,
            "overall_depth_level": depth_level
        }
    
    def _overall_assessment(self, results: Dict) -> Dict:
        """ĐÁNH GIÁ TỔNG THỂ KẾT QUẢ PHÂN TÍCH"""
        
        assessment = {
            "analysis_coverage": self._calculate_coverage(results),
            "analysis_depth_achieved": self._assess_achieved_depth(results),
            "insight_quality": self._assess_insight_quality(results),
            "practical_usefulness": self._assess_practical_usefulness(results),
            "overall_rating": 0
        }
        
        # Tính điểm tổng hợp
        weights = {
            "analysis_coverage": 0.3,
            "analysis_depth_achieved": 0.3,
            "insight_quality": 0.25,
            "practical_usefulness": 0.15
        }
        
        total_score = 0
        total_weight = 0
        
        for criterion, weight in weights.items():
            if criterion in assessment and isinstance(assessment[criterion], (int, float)):
                total_score += assessment[criterion] * weight
                total_weight += weight
        
        if total_weight > 0:
            overall_rating = total_score / total_weight
        else:
            overall_rating = 0
        
        assessment["overall_rating"] = overall_rating
        assessment["rating_level"] = self._determine_rating_level(overall_rating)
        
        return assessment
    
    def _calculate_coverage(self, results: Dict) -> float:
        """TÍNH ĐỘ BAO PHỦ CỦA PHÂN TÍCH"""
        
        expected_keys = [
            "surface_scan", "pattern_recognition", "scenario_prediction",
            "insight_synthesis", "overall_assessment"
        ]
        
        present_keys = [key for key in expected_keys if key in results]
        
        coverage = len(present_keys) / len(expected_keys) * 100
        
        return coverage
    
    def _assess_achieved_depth(self, results: Dict) -> float:
        """ĐÁNH GIÁ ĐỘ SÂU ĐẠT ĐƯỢC"""
        
        depth_indicators = {
            "has_deep_pattern_analysis": "pattern_recognition" in results and 
                                       "deep_pattern_analysis" in results["pattern_recognition"],
            "has_multi_layer_predictions": "scenario_prediction" in results and 
                                         "layer1_algorithmic" in results["scenario_prediction"],
            "has_hidden_gap_analysis": "logic_chain_analysis" in results and 
                                     "hidden_gaps" in results["logic_chain_analysis"],
            "has_multi_dimensional_insights": "insight_synthesis" in results and 
                                            "mathematical_insights" in results["insight_synthesis"]
        }
        
        achieved_depth = sum(1 for value in depth_indicators.values() if value) / len(depth_indicators) * 100
        
        return achieved_depth
    
    def _assess_insight_quality(self, results: Dict) -> float:
        """ĐÁNH GIÁ CHẤT LƯỢNG INS

  # ========== BỔ SUNG 4 CLASS PHỤ TRỢ ĐÃ THIẾU ==========

class StepAnalyzer:
    """PHÂN TÍCH CHI TIẾT TỪNG BƯỚC GIẢI CỦA HỌC SINH"""
    
    def __init__(self):
        self.reasoning_keywords = ["vì", "do", "nên", "suy ra", "⇒", "→", "do đó", "từ đó", "vậy"]
        self.math_operations = ["=", "+", "-", "×", "÷", "√", "∫", "∑", "∏", "→", "∈", "⊂", "∠", "∥", "⊥"]
        
    def analyze_steps(self, solution_text: str) -> List[StepAnalysis]:
        """
        PHÂN TÍCH TỪNG BƯỚC TRONG LỜI GIẢI
        
        Args:
            solution_text: Toàn bộ lời giải học sinh
            
        Returns:
            Danh sách StepAnalysis cho từng bước
        """
        
        # Phân tách thành các bước
        steps_raw = self._split_into_steps(solution_text)
        
        step_analyses = []
        for i, step_text in enumerate(steps_raw, 1):
            analysis = self._analyze_single_step(i, step_text)
            step_analyses.append(analysis)
            
        return step_analyses
    
    def _split_into_steps(self, solution_text: str) -> List[str]:
        """PHÂN TÁCH VĂN BẢN THÀNH CÁC BƯỚC RIÊNG LẺ"""
        
        # Các dấu hiệu phân tách bước
        step_delimiters = [
            "Bước", "bước", "bước 1", "bước 2", "bước 3", "bước 4", "bước 5",
            "1)", "2)", "3)", "4)", "5)", "6)", "7)", "8)", "9)", "10)",
            "•", "✓", "→", "⇒", "do đó", "tiếp theo", "sau đó",
            "đầu tiên", "thứ nhất", "thứ hai", "thứ ba", "cuối cùng"
        ]
        
        lines = [line.strip() for line in solution_text.split('\n') if line.strip()]
        steps = []
        current_step = []
        
        for line in lines:
            is_new_step = any(line.lower().startswith(delim.lower()) for delim in step_delimiters)
            
            if is_new_step and current_step:
                steps.append(' '.join(current_step))
                current_step = [line]
            else:
                current_step.append(line)
        
        if current_step:
            steps.append(' '.join(current_step))
            
        return steps
    
    def _analyze_single_step(self, step_num: int, step_text: str) -> StepAnalysis:
        """PHÂN TÍCH CHI TIẾT MỘT BƯỚC"""
        
        # Làm sạch văn bản
        cleaned = self._clean_step_text(step_text)
        
        # Trích xuất thông tin
        math_ops = self._extract_mathematical_operations(cleaned)
        logical_connectors = self._extract_logical_connectors(cleaned)
        variables = self._extract_variables(cleaned)
        assumptions = self._extract_assumptions(cleaned)
        
        # Đánh giá chất lượng
        completeness = self._assess_completeness(cleaned, math_ops, logical_connectors)
        quality_score = self._calculate_quality_score(cleaned, math_ops, logical_connectors, assumptions)
        potential_issues = self._identify_potential_issues(cleaned, math_ops, logical_connectors)
        improvements = self._suggest_improvements(cleaned, potential_issues)
        
        return StepAnalysis(
            step_number=step_num,
            raw_content=step_text,
            cleaned_content=cleaned,
            mathematical_operations=math_ops,
            logical_connectors=logical_connectors,
            variables_involved=variables,
            assumptions_made=assumptions,
            completeness_status=completeness,
            quality_score=quality_score,
            potential_issues=potential_issues,
            improvement_suggestions=improvements
        )
    
    def _clean_step_text(self, text: str) -> str:
        """LÀM SẠCH VÀ CHUẨN HÓA VĂN BẢN BƯỚC"""
        import re
        
        # Loại bỏ số bước và ký tự đặc biệt ở đầu
        cleaned = re.sub(r'^(Bước\s*\d+[:\.\)\s]*|bước\s*\d+[:\.\)\s]*|\d+[\.\)]\s*)', '', text)
        
        # Chuẩn hóa khoảng trắng
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        # Chuẩn hóa ký hiệu toán học
        replacements = {
            '\\times': '×',
            '\\div': '÷',
            '\\sqrt': '√',
            '\\int': '∫',
            '\\sum': '∑',
            '\\prod': '∏',
            '\\to': '→',
            '\\in': '∈',
            '\\subset': '⊂',
            '\\angle': '∠',
            '\\parallel': '∥',
            '\\perp': '⊥',
            '\\infty': '∞',
            '\\pi': 'π'
        }
        
        for latex, symbol in replacements.items():
            cleaned = cleaned.replace(latex, symbol)
            
        return cleaned
    
    def _extract_mathematical_operations(self, text: str) -> List[str]:
        """TRÍCH XUẤT CÁC PHÉP TOÁN"""
        operations = []
        
        for op in self.math_operations:
            if op in text:
                # Tìm ngữ cảnh xung quanh phép toán
                start = max(0, text.find(op) - 20)
                end = min(len(text), text.find(op) + 20)
                context = text[start:end]
                operations.append(f"{op} ({context.strip()})")
                
        return operations
    
    def _extract_logical_connectors(self, text: str) -> List[str]:
        """TRÍCH XUẤT TỪ NỐI LOGIC"""
        connectors = []
        text_lower = text.lower()
        
        for connector in self.reasoning_keywords:
            if connector in text_lower:
                connectors.append(connector)
                
        return connectors
    
    def _extract_variables(self, text: str) -> List[str]:
        """TRÍCH XUẤT BIẾN SỐ"""
        import re
        
        # Tìm các chữ cái đơn lẻ (biến thông thường)
        single_vars = re.findall(r'\b[a-zA-Z]\b', text)
        
        # Tìm các ký hiệu có subscript (x₁, y₂)
        subscript_vars = re.findall(r'[a-zA-Z]_\{?\d+\}?', text)
        
        # Tìm các biến ghép (AB, CD)
        compound_vars = re.findall(r'\b[A-Z]{2,}\b', text)
        
        # Lọc bỏ từ thông dụng
        common_words = {'và', 'có', 'là', 'để', 'từ', 'theo', 'ta', 'cho', 'với'}
        filtered_vars = [v for v in single_vars if v.lower() not in common_words]
        
        return list(set(filtered_vars + subscript_vars + compound_vars))
    
    def _extract_assumptions(self, text: str) -> List[str]:
        """TRÍCH XUẤT CÁC GIẢ ĐỊNH"""
        import re
        
        assumptions = []
        text_lower = text.lower()
        
        # Tìm các mẫu giả định
        assumption_patterns = [
            r'giả sử\s+(.+?)(?:\.|,)',
            r'cho\s+(.+?)(?:\.|,)',
            r'với\s+(.+?)(?:\.|,)',
            r'ta có\s+(.+?)(?:\.|,)',
            r'biết rằng\s+(.+?)(?:\.|,)'
        ]
        
        for pattern in assumption_patterns:
            matches = re.findall(pattern, text_lower)
            assumptions.extend(matches)
            
        return assumptions
    
    def _assess_completeness(self, text: str, math_ops: List[str], 
                           logical_connectors: List[str]) -> str:
        """ĐÁNH GIÁ ĐỘ ĐỦ CỦA BƯỚC"""
        
        # Nếu có cả phép toán và lập luận → COMPLETE
        if math_ops and logical_connectors:
            return "COMPLETE"
        
        # Chỉ có phép toán, không có lập luận → PARTIAL
        elif math_ops and not logical_connectors:
            return "PARTIAL"
        
        # Không có gì → INCOMPLETE
        else:
            return "INCOMPLETE"
    
    def _calculate_quality_score(self, text: str, math_ops: List[str], 
                               logical_connectors: List[str], 
                               assumptions: List[str]) -> float:
        """TÍNH ĐIỂM CHẤT LƯỢNG (0-1)"""
        
        score = 0.0
        
        # Độ dài vừa phải (20-150 ký tự)
        length = len(text)
        if 20 <= length <= 150:
            score += 0.3
        elif length < 20:
            score += 0.1
        else:
            score += 0.2
        
        # Có phép toán
        if math_ops:
            score += 0.3
            
        # Có lập luận logic
        if logical_connectors:
            score += 0.3
            
        # Có giả định rõ ràng
        if assumptions:
            score += 0.1
            
        return min(1.0, score)
    
    def _identify_potential_issues(self, text: str, math_ops: List[str], 
                                  logical_connectors: List[str]) -> List[str]:
        """XÁC ĐỊNH VẤN ĐỀ TIỀM ẨN"""
        
        issues = []
        text_lower = text.lower()
        
        # Thiếu lập luận
        if math_ops and not logical_connectors:
            issues.append("Có phép toán nhưng thiếu lập luận")
            
        # Quá ngắn
        if len(text) < 15:
            issues.append("Bước quá ngắn, có thể thiếu thông tin")
            
        # Quá dài
        if len(text) > 200:
            issues.append("Bước quá dài, nên chia nhỏ")
            
        # Thiếu ký hiệu toán học
        if not math_ops and any(kw in text_lower for kw in ["tính", "tìm", "chứng minh"]):
            issues.append("Có lời nhưng thiếu ký hiệu toán học cụ thể")
            
        return issues
    
    def _suggest_improvements(self, text: str, issues: List[str]) -> List[str]:
        """ĐỀ XUẤT CẢI THIỆN"""
        
        suggestions = []
        
        for issue in issues:
            if "thiếu lập luận" in issue:
                suggestions.append("Thêm từ nối logic như 'vì... nên...', 'do đó...'")
            elif "quá ngắn" in issue:
                suggestions.append("Bổ sung giải thích cho phép toán")
            elif "quá dài" in issue:
                suggestions.append("Chia thành 2-3 bước nhỏ hơn")
            elif "thiếu ký hiệu" in issue:
                suggestions.append("Viết rõ công thức, phương trình thay vì mô tả bằng lời")
                
        return suggestions


class LogicChainBuilder:
    """XÂY DỰNG CHUỖI LOGIC TỪ CÁC BƯỚC PHÂN TÍCH"""
    
    def __init__(self):
        self.connection_threshold = 0.5
        
    def build_chain(self, step_analyses: List[StepAnalysis]) -> ChainAnalysis:
        """
        XÂY DỰNG CHUỖI LOGIC TỪ CÁC BƯỚC
        
        Args:
            step_analyses: Danh sách phân tích từng bước
            
        Returns:
            Phân tích chuỗi logic hoàn chỉnh
        """
        
        if not step_analyses:
            return ChainAnalysis(
                chain_id="EMPTY",
                steps=[],
                logical_flow=[],
                connection_strengths=[],
                weakest_links=[],
                overall_coherence=0.0,
                missing_connections=[],
                suggested_bridges=[]
            )
        
        # Xây dựng luồng logic
        logical_flow = self._build_logical_flow(step_analyses)
        
        # Tính độ mạnh kết nối giữa các bước
        connection_strengths = self._calculate_connection_strengths(step_analyses)
        
        # Tìm weak links
        weakest_links = self._identify_weakest_links(step_analyses, connection_strengths)
        
        # Tìm kết nối bị thiếu
        missing_connections = self._identify_missing_connections(step_analyses, logical_flow)
        
        # Đề xuất cầu nối
        suggested_bridges = self._suggest_bridges(missing_connections, step_analyses)
        
        # Tính độ mạch lạc tổng thể
        overall_coherence = self._calculate_overall_coherence(connection_strengths)
        
        return ChainAnalysis(
            chain_id=f"CHAIN_{hash(str(step_analyses)) % 10000:04d}",
            steps=step_analyses,
            logical_flow=logical_flow,
            connection_strengths=connection_strengths,
            weakest_links=weakest_links,
            overall_coherence=overall_coherence,
            missing_connections=missing_connections,
            suggested_bridges=suggested_bridges
        )
    
    def _build_logical_flow(self, steps: List[StepAnalysis]) -> List[Dict]:
        """XÂY DỰNG LUỒNG LOGIC GIỮA CÁC BƯỚC"""
        
        flow = []
        
        for i in range(len(steps)):
            current = steps[i]
            
            flow_node = {
                "step": current.step_number,
                "content_summary": current.cleaned_content[:50] + ("..." if len(current.cleaned_content) > 50 else ""),
                "variables": current.variables_involved,
                "assumptions": current.assumptions_made,
                "connects_to": []
            }
            
            # Tìm các bước kết nối
            if i > 0:
                prev = steps[i-1]
                connection_strength = self._calculate_step_connection(prev, current)
                
                if connection_strength > self.connection_threshold:
                    flow_node["connects_to"].append({
                        "from_step": prev.step_number,
                        "strength": connection_strength,
                        "connection_type": self._determine_connection_type(prev, current)
                    })
            
            flow.append(flow_node)
            
        return flow
    
    def _calculate_step_connection(self, step1: StepAnalysis, step2: StepAnalysis) -> float:
        """TÍNH ĐỘ MẠNH KẾT NỐI GIỮA 2 BƯỚC"""
        
        strength = 0.0
        
        # 1. Biến chung (40%)
        vars1 = set(step1.variables_involved)
        vars2 = set(step2.variables_involved)
        common_vars = vars1.intersection(vars2)
        
        if vars1 or vars2:
            var_similarity = len(common_vars) / max(len(vars1), len(vars2))
            strength += var_similarity * 0.4
            
        # 2. Lập luận logic (30%)
        connectors1 = set(step1.logical_connectors)
        connectors2 = set(step2.logical_connectors)
        
        if connectors1 or connectors2:
            connector_score = 1.0 if (connectors1 and connectors2) else 0.5
            strength += connector_score * 0.3
            
        # 3. Nội dung tương đồng (30%)
        content_similarity = self._calculate_content_similarity(
            step1.cleaned_content,
            step2.cleaned_content
        )
        strength += content_similarity * 0.3
        
        return min(1.0, strength)
    
    def _calculate_content_similarity(self, text1: str, text2: str) -> float:
        """TÍNH ĐỘ TƯƠNG ĐỒNG NỘI DUNG"""
        from difflib import SequenceMatcher
        return SequenceMatcher(None, text1, text2).ratio()
    
    def _determine_connection_type(self, step1: StepAnalysis, step2: StepAnalysis) -> str:
        """XÁC ĐỊNH LOẠI KẾT NỐI"""
        
        # Nếu có biến chung
        common_vars = set(step1.variables_involved).intersection(set(step2.variables_involved))
        if common_vars:
            return "VARIABLE_TRANSFER"
        
        # Nếu có từ nối logic
        if step2.logical_connectors:
            return "LOGICAL_INFERENCE"
        
        # Nếu có giả định được sử dụng
        for assumption in step1.assumptions_made:
            if assumption in step2.cleaned_content.lower():
                return "ASSUMPTION_APPLICATION"
                
        return "WEAK_CONNECTION"
    
    def _calculate_connection_strengths(self, steps: List[StepAnalysis]) -> List[float]:
        """TÍNH ĐỘ MẠNH KẾT NỐI CHO TOÀN BỘ CHUỖI"""
        
        strengths = []
        
        for i in range(len(steps) - 1):
            strength = self._calculate_step_connection(steps[i], steps[i+1])
            strengths.append(strength)
            
        return strengths
    
    def _identify_weakest_links(self, steps: List[StepAnalysis], 
                              connection_strengths: List[float]) -> List[Tuple[int, int, str]]:
        """TÌM CÁC LIÊN KẾT YẾU TRONG CHUỖI"""
        
        weakest_links = []
        
        if not connection_strengths:
            return weakest_links
        
        # Tìm các kết nối dưới ngưỡng
        for i, strength in enumerate(connection_strengths):
            if strength < self.connection_threshold:
                weakest_links.append((
                    steps[i].step_number,
                    steps[i+1].step_number,
                    f"Kết nối yếu (strength={strength:.2f})"
                ))
                
        return weakest_links
    
    def _identify_missing_connections(self, steps: List[StepAnalysis], 
                                    logical_flow: List[Dict]) -> List[str]:
        """TÌM CÁC KẾT NỐI BỊ THIẾU"""
        
        missing = []
        
        # Kiểm tra xem mỗi bước có kết nối với bước trước không
        for i in range(1, len(steps)):
            flow_node = logical_flow[i]
            
            if not flow_node["connects_to"]:
                missing.append(
                    f"Bước {steps[i].step_number} không kết nối rõ ràng với bước trước"
                )
        
        return missing
    
    def _suggest_bridges(self, missing_connections: List[str], 
                        steps: List[StepAnalysis]) -> List[str]:
        """ĐỀ XUẤT CẦU NỐI CHO CÁC KẾT NỐI BỊ THIẾU"""
        
        suggestions = []
        
        for missing in missing_connections:
            # Tìm số bước từ thông báo
            import re
            match = re.search(r'Bước (\d+)', missing)
            if match:
                step_num = int(match.group(1))
                
                if 1 <= step_num <= len(steps):
                    step = steps[step_num - 1]
                    prev_step = steps[step_num - 2] if step_num > 1 else None
                    
                    if prev_step:
                        suggestion = self._create_bridge_suggestion(prev_step, step)
                        suggestions.append(suggestion)
        
        return suggestions
    
    def _create_bridge_suggestion(self, prev_step: StepAnalysis, 
                                 current_step: StepAnalysis) -> str:
        """TẠO ĐỀ XUẤT CẦU NỐI CỤ THỂ"""
        
        # Tìm biến chung
        common_vars = set(prev_step.variables_involved).intersection(
            set(current_step.variables_involved)
        )
        
        if common_vars:
            var_str = ", ".join(common_vars)
            return f"Dùng biến {var_str} để kết nối bước {prev_step.step_number} và {current_step.step_number}"
        
        # Nếu không có biến chung, đề xuất lập luận
        return f"Thêm lập luận 'Vì [kết quả bước {prev_step.step_number}] nên [bắt đầu bước {current_step.step_number}]'"
    
    def _calculate_overall_coherence(self, connection_strengths: List[float]) -> float:
        """TÍNH ĐỘ MẠCH LẠC TỔNG THỂ CỦA CHUỖI"""
        
        if not connection_strengths:
            return 0.0
        
        # Độ mạch lạc là trung bình độ mạnh kết nối
        return sum(connection_strengths) / len(connection_strengths)


class SolutionOptimizer:
    """TỐI ƯU HÓA ĐƯỜNG ĐI GIẢI BÀI TOÁN"""
    
    def __init__(self):
        self.optimization_criteria = {
            "BREVITY": {"weight": 0.3, "description": "Độ ngắn gọn"},
            "CLARITY": {"weight": 0.3, "description": "Độ rõ ràng"},
            "RIGOR": {"weight": 0.2, "description": "Độ chặt chẽ"},
            "CREATIVITY": {"weight": 0.2, "description": "Độ sáng tạo"}
        }
    
    def analyze_current_path(self, solution_text: str) -> Dict:
        """
        PHÂN TÍCH ĐƯỜNG ĐI HIỆN TẠI
        
        Args:
            solution_text: Lời giải hiện tại
            
        Returns:
            Phân tích chi tiết đường đi
        """
        
        # Phân tích cơ bản
        step_analyzer = StepAnalyzer()
        steps = step_analyzer.analyze_steps(solution_text)
        
        # Tính các chỉ số
        metrics = {
            "length": len(steps),
            "avg_step_length": sum(len(s.cleaned_content) for s in steps) / len(steps) if steps else 0,
            "reasoning_steps": sum(1 for s in steps if s.logical_connectors),
            "math_steps": sum(1 for s in steps if s.mathematical_operations),
            "quality_avg": sum(s.quality_score for s in steps) / len(steps) if steps else 0
        }
        
        # Đánh giá theo tiêu chí
        criterion_scores = {}
        
        # BREVITY: càng ít bước càng tốt (chuẩn hóa: 5 bước là tối ưu)
        if metrics["length"] <= 5:
            brevity_score = 1.0
        elif metrics["length"] <= 10:
            brevity_score = 0.7
        elif metrics["length"] <= 15:
            brevity_score = 0.4
        else:
            brevity_score = 0.1
        criterion_scores["BREVITY"] = brevity_score
        
        # CLARITY: độ dài bước vừa phải, có lập luận
        clarity_score = 0.0
        if 50 <= metrics["avg_step_length"] <= 120:
            clarity_score += 0.5
        if metrics["reasoning_steps"] / max(metrics["length"], 1) > 0.5:
            clarity_score += 0.5
        criterion_scores["CLARITY"] = clarity_score
        
        # RIGOR: có phép toán, chất lượng cao
        rigor_score = 0.0
        if metrics["math_steps"] / max(metrics["length"], 1) > 0.7:
            rigor_score += 0.6
        rigor_score += metrics["quality_avg"] * 0.4
        criterion_scores["RIGOR"] = min(1.0, rigor_score)
        
        # CREATIVITY: đa dạng phương pháp (ước tính)
        # Giả sử nếu có trên 3 loại phép toán khác nhau thì có tính sáng tạo
        all_ops = []
        for step in steps:
            all_ops.extend(step.mathematical_operations)
        unique_ops = len(set(all_ops))
        
        if unique_ops >= 4:
            creativity_score = 0.9
        elif unique_ops >= 2:
            creativity_score = 0.6
        else:
            creativity_score = 0.3
        criterion_scores["CREATIVITY"] = creativity_score
        
        # Tổng điểm
        total_score = sum(
            criterion_scores[crit] * self.optimization_criteria[crit]["weight"]
            for crit in criterion_scores
        )
        
        return {
            "steps": steps,
            "metrics": metrics,
            "criterion_scores": criterion_scores,
            "total_score": total_score,
            "optimization_potential": 1.0 - total_score  # Tiềm năng cải thiện
        }
    
    def generate_alternative_paths(self, solution_text: str,
                                 pattern_recognition: Dict,
                                 scenario_prediction: Dict) -> List[Dict]:
        """
        SINH CÁC ĐƯỜNG ĐI THAY THẾ
        
        Args:
            solution_text: Lời giải gốc
            pattern_recognition: Nhận diện pattern
            scenario_prediction: Dự đoán kịch bản
            
        Returns:
            Danh sách đường đi thay thế
        """
        
        alternative_paths = []
        
        # Lấy các kịch bản dự đoán
        scenarios = scenario_prediction.get("layer1_algorithmic", [])
        
        for i, scenario in enumerate(scenarios[:3]):  # Xét 3 kịch bản đầu
            alt_path = {
                "name": f"Alternative_{i+1}",
                "scenario": scenario.get("name", ""),
                "steps": scenario.get("steps", []),
                "estimated_length": len(scenario.get("steps", [])),
                "elegance": scenario.get("elegance", 0.5),
                "advantages": self._extract_advantages(scenario, pattern_recognition),
                "disadvantages": self._extract_disadvantages(scenario, solution_text)
            }
            
            alternative_paths.append(alt_path)
        
        return alternative_paths
    
    def evaluate_paths_by_criteria(self, current_path: Dict,
                                 alternative_paths: List[Dict]) -> List[Dict]:
        """
        ĐÁNH GIÁ CÁC ĐƯỜNG ĐI THEO TIÊU CHÍ
        
        Returns:
            Danh sách đường đi đã đánh giá
        """
        
        evaluated_paths = []
        
        # Đánh giá đường đi hiện tại
        current_eval = self._evaluate_single_path(current_path, is_current=True)
        evaluated_paths.append(current_eval)
        
        # Đánh giá các đường đi thay thế
        for alt_path in alternative_paths:
            alt_eval = self._evaluate_single_path(alt_path, is_current=False)
            evaluated_paths.append(alt_eval)
        
        # Sắp xếp theo điểm tổng
        evaluated_paths.sort(key=lambda x: x["total_score"], reverse=True)
        
        return evaluated_paths
    
    def select_optimal_path(self, evaluated_paths: List[Dict]) -> Dict:
        """
        CHỌN ĐƯỜNG ĐI TỐI ƯU
        
        Returns:
            Đường đi tối ưu với lý do lựa chọn
        """
        
        if not evaluated_paths:
            return {"error": "Không có đường đi để lựa chọn"}
        
        optimal = evaluated_paths[0]
        
        # Thêm lý do lựa chọn
        optimal["selection_reason"] = self._generate_selection_reason(
            optimal, evaluated_paths
        )
        
        return optimal
    
    def generate_improvement_suggestions(self, current_path: Dict,
                                       optimal_path: Dict) -> List[str]:
        """
        SINH ĐỀ XUẤT CẢI THIỆN
        
        Returns:
            Danh sách đề xuất cụ thể
        """
        
        suggestions = []
        
        # So sánh các tiêu chí
        current_scores = current_path.get("criterion_scores", {})
        optimal_scores = optimal_path.get("criterion_scores", {})
        
        for criterion in self.optimization_criteria:
            current = current_scores.get(criterion, 0)
            optimal = optimal_scores.get(criterion, 0)
            
            if optimal > current + 0.2:  # Có thể cải thiện đáng kể
                suggestion = self._generate_criterion_suggestion(criterion, current, optimal)
                suggestions.append(suggestion)
        
        return suggestions
    
    # ========== PHƯƠNG THỨC PHỤ TRỢ ==========
    
    def _extract_advantages(self, scenario: Dict, pattern_recognition: Dict) -> List[str]:
        """TRÍCH XUẤT ƯU ĐIỂM CỦA KỊCH BẢN"""
        
        advantages = []
        
        elegance = scenario.get("elegance", 0)
        if elegance > 0.7:
            advantages.append("Giải pháp thanh lịch, ngắn gọn")
        
        complexity = scenario.get("complexity", 0.5)
        if complexity < 0.4:
            advantages.append("Đơn giản, dễ hiểu")
        elif complexity > 0.8:
            advantages.append("Mạnh mẽ, xử lý được nhiều trường hợp")
        
        variations = scenario.get("elegant_variations", [])
        if variations:
            advantages.append(f"Có {len(variations)} biến thể tối ưu")
        
        return advantages
    
    def _extract_disadvantages(self, scenario: Dict, original_solution: str) -> List[str]:
        """TRÍCH XUẤT NHƯỢC ĐIỂM"""
        
        disadvantages = []
        
        steps = scenario.get("steps", [])
        if len(steps) > 10:
            disadvantages.append("Hơi dài so với lời giải gốc")
        
        complexity = scenario.get("complexity", 0.5)
        if complexity > 0.7:
            disadvantages.append("Phức tạp, khó áp dụng")
        
        # So với lời giải gốc
        original_steps = original_solution.count('\n') + 1
        if len(steps) > original_steps * 1.5:
            disadvantages.append(f"Dài hơn {len(steps)/original_steps:.1f} lần so với cách hiện tại")
        
        return disadvantages
    
    def _evaluate_single_path(self, path: Dict, is_current: bool) -> Dict:
        """ĐÁNH GIÁ MỘT ĐƯỜNG ĐI"""
        
        if is_current:
            # Đường đi hiện tại đã có phân tích đầy đủ
            scores = path.get("criterion_scores", {})
        else:
            # Đánh giá đường đi thay thế
            scores = self._estimate_criterion_scores(path)
        
        # Tính tổng điểm
        total_score = sum(
            scores.get(crit, 0.5) * self.optimization_criteria[crit]["weight"]
            for crit in self.optimization_criteria
        )
        
        return {
            "name": path.get("name", "Unknown"),
            "is_current": is_current,
            "criterion_scores": scores,
            "total_score": total_score,
            "estimated_improvement": total_score - (0.5 if not is_current else 0)
        }
    
    def _estimate_criterion_scores(self, path: Dict) -> Dict[str, float]:
        """ƯỚC TÍNH ĐIỂM TIÊU CHÍ CHO ĐƯỜNG ĐI MỚI"""
        
        scores = {}
        
        # BREVITY: dựa trên số bước
        length = path.get("estimated_length", 10)
        if length <= 5:
            scores["BREVITY"] = 1.0
        elif length <= 8:
            scores["BREVITY"] = 0.8
        elif length <= 12:
            scores["BREVITY"] = 0.5
        else:
            scores["BREVITY"] = 0.2
        
        # CLARITY: dựa trên elegance và advantages
        elegance = path.get("elegance", 0.5)
        advantages = path.get("advantages", [])
        
        clarity = elegance * 0.6
        if any("dễ hiểu" in adv.lower() or "đơn giản" in adv.lower() for adv in advantages):
            clarity += 0.4
        scores["CLARITY"] = min(1.0, clarity)
        
        # RIGOR: giả định đường đi mới có độ chặt chẽ cao
        scores["RIGOR"] = 0.7
        
        # CREATIVITY: dựa trên số lượng advantages và elegance
        creativity = 0.0
        if elegance > 0.7:
            creativity += 0.5
        creativity += min(len(advantages) * 0.1, 0.5)
        scores["CREATIVITY"] = creativity
        
        return scores
    
    def _generate_selection_reason(self, optimal_path: Dict,
                                 all_paths: List[Dict]) -> str:
        """TẠO LÝ DO LỰA CHỌN"""
        
        if optimal_path["is_current"]:
            return "Đường đi hiện tại đã tối ưu, không cần thay đổi"
        
        # So sánh với đường đi hiện tại
        current_path = next((p for p in all_paths if p["is_current"]), None)
        
        if current_path:
            improvement = optimal_path["total_score"] - current_path["total_score"]
            
            if improvement > 0.3:
                return f"Tốt hơn đáng kể so với cách hiện tại (+{improvement:.2f} điểm)"
            elif improvement > 0.1:
                return f"Tốt hơn một chút so với cách hiện tại (+{improvement:.2f} điểm)"
            else:
                return "Tương đương với cách hiện tại, nhưng có thể thử để đa dạng hóa"
        
        return "Đường đi được chọn vì có điểm tổng cao nhất"
    
    def _generate_criterion_suggestion(self, criterion: str,
                                     current_score: float,
                                     optimal_score: float) -> str:
        """TẠO ĐỀ XUẤT CẢI THIỆN CHO TIÊU CHÍ"""
        
        suggestions = {
            "BREVITY": {
                "low": "Giảm số bước bằng cách gộp các phép toán tương tự",
                "medium": "Tìm cách giải ngắn hơn, loại bỏ bước thừa",
                "high": "Đã ngắn gọn, có thể giữ nguyên"
            },
            "CLARITY": {
                "low": "Thêm giải thích cho từng bước, dùng từ nối logic",
                "medium": "Trình bày rõ ràng hơn, chia nhỏ bước phức tạp",
                "high": "Đã rõ ràng, có thể thêm hình minh họa nếu cần"
            },
            "RIGOR": {
                "low": "Bổ sung điều kiện, kiểm tra tính hợp lệ của phép toán",
                "medium": "Chứng minh đầy đủ hơn, tránh nhảy bước",
                "high": "Đã chặt chẽ, có thể thêm phần kiểm chứng"
            },
            "CREATIVITY": {
                "low": "Thử cách giải khác, áp dụng phương pháp mới",
                "medium": "Kết hợp nhiều phương pháp, tìm cách giải độc đáo",
                "high": "Đã sáng tạo, có thể phát triển thành phương pháp tổng quát"
            }
        }
        
        # Xác định mức độ cần cải thiện
        if optimal_score - current_score > 0.4:
            level = "low"
        elif optimal_score - current_score > 0.2:
            level = "medium"
        else:
            level = "high"
        
        criterion_name = self.optimization_criteria[criterion]["description"]
        suggestion = suggestions[criterion].get(level, "Có thể cải thiện")
        
        return f"{criterion_name}: {suggestion}"


class InsightSynthesizer:
    """TỔNG HỢP INSIGHT ĐA CHIỀU TỪ BÀI TOÁN"""
    
    def __init__(self):
        self.insight_categories = [
            "mathematical", "pedagogical", "cognitive", 
            "historical", "creative"
        ]
    
    def extract_mathematical_insights(self, problem_data: Dict,
                                    previous_results: Dict) -> List[ProblemInsight]:
        """
        TRÍCH XUẤT INSIGHT TOÁN HỌC
        
        Returns:
            Danh sách insight toán học
        """
        
        insights = []
        
        # Insight về pattern
        pattern_recognition = previous_results.get("pattern_recognition", {})
        primary_pattern = pattern_recognition.get("primary_pattern")
        
        if primary_pattern:
            insights.append(ProblemInsight(
                insight_type="PATTERN_DISCOVERY",
                content=f"Nhận diện pattern: {primary_pattern.get('pattern_name')}",
                depth_level=2,
                evidence=[primary_pattern.get("signatures_found", [])[0] if primary_pattern.get("signatures_found") else ""],
                applications=["Giải bài toán tương tự", "Nhận diện nhanh dạng bài"],
                related_patterns=pattern_recognition.get("all_patterns", []),
                confidence=primary_pattern.get("match_score", 0.5)
            ))
        
        # Insight về phương pháp giải
        scenario_prediction = previous_results.get("scenario_prediction", {})
        top_scenario = scenario_prediction.get("recommended_primary_scenario")
        
        if top_scenario:
            insights.append(ProblemInsight(
                insight_type="SOLUTION_STRATEGY",
                content=f"Chiến lược giải tối ưu: {top_scenario.get('name')}",
                depth_level=3,
                evidence=[f"Xác suất: {top_scenario.get('probability', 0):.1%}"],
                applications=["Áp dụng cho bài toán cùng dạng", "Dạy học sinh phương pháp này"],
                related_patterns=[primary_pattern.get("pattern_name")] if primary_pattern else [],
                confidence=top_scenario.get("probability", 0.5)
            ))
        
        # Insight về độ khó
        surface_scan = previous_results.get("surface_scan", {})
        complexity = surface_scan.get("complexity_estimate", 5)
        
        insights.append(ProblemInsight(
            insight_type="DIFFICULTY_ANALYSIS",
            content=f"Độ khó ước tính: {complexity}/10",
            depth_level=1,
            evidence=[f"Mật độ toán học: {surface_scan.get('mathematical_density', 0):.2f}"],
            applications=["Phân loại bài tập", "Xác định thời gian cần thiết để giải"],
            related_patterns=[],
            confidence=0.8
        ))
        
        return insights
    
    def extract_pedagogical_insights(self, problem_data: Dict,
                                   previous_results: Dict) -> List[ProblemInsight]:
        """
        TRÍCH XUẤT INSIGHT SƯ PHẠM
        
        Returns:
            Danh sách insight sư phạm
        """
        
        insights = []
        
        # Insight về lỗi thường gặp
        scenario_prediction = previous_results.get("scenario_prediction", {})
        error_scenarios = scenario_prediction.get("layer2_error", [])
        
        for error in error_scenarios[:2]:  # Lấy 2 lỗi phổ biến nhất
            insights.append(ProblemInsight(
                insight_type="COMMON_ERROR",
                content=f"Học sinh thường mắc lỗi: {error.get('error_type')}",
                depth_level=2,
                evidence=[f"Mô tả: {error.get('description', '')}", 
                         f"Xác suất: {error.get('probability', 0):.1%}"],
                applications=["Cảnh báo học sinh trước", "Thiết kế bài tập phòng ngừa"],
                related_patterns=[],
                confidence=error.get("probability", 0.5)
            ))
        
        # Insight về điểm mạnh/yếu trong lời giải
        logic_chain = previous_results.get("logic_chain_analysis", {})
        quality_assessment = logic_chain.get("quality_assessment", {})
        
        if quality_assessment:
            strengths = quality_assessment.get("strengths", [])
            weaknesses = quality_assessment.get("weaknesses", [])
            
            for strength in strengths[:2]:
                insights.append(ProblemInsight(
                    insight_type="STRENGTH_IDENTIFICATION",
                    content=f"Điểm mạnh: {strength}",
                    depth_level=2,
                    evidence=["Phân tích chất lượng chuỗi logic"],
                    applications=["Khen ngợi học sinh", "Khuyến khích phát huy"],
                    related_patterns=[],
                    confidence=0.7
                ))
            
            for weakness in weaknesses[:2]:
                insights.append(ProblemInsight(
                    insight_type="IMPROVEMENT_OPPORTUNITY",
                    content=f"Cần cải thiện: {weakness}",
                    depth_level=2,
                    evidence=["Phân tích chất lượng chuỗi logic"],
                    applications=["Hướng dẫn học sinh sửa lỗi", "Thiết kế bài tập bổ trợ"],
                    related_patterns=[],
                    confidence=0.7
                ))
        
        return insights
    
    def extract_cognitive_insights(self, problem_data: Dict,
                                 previous_results: Dict) -> List[ProblemInsight]:
        """
        TRÍCH XUẤT INSIGHT NHẬN THỨC
        
        Returns:
            Danh sách insight nhận thức
        """
        
        insights = []
        
        # Insight về tư duy học sinh
        student_solution = problem_data.get("student_solution", "")
        if student_solution:
            # Phân tích mức độ tư duy
            thinking_level = self._assess_thinking_level(student_solution)
            
            insights.append(ProblemInsight(
                insight_type="COGNITIVE_LEVEL",
                content=f"Mức độ tư duy: {thinking_level}",
                depth_level=3,
                evidence=[f"Phân tích lời giải học sinh: {student_solution[:50]}..."],
                applications=["Điều chỉnh phương pháp dạy", "Giao bài tập phù hợp"],
                related_patterns=[],
                confidence=0.6
            ))
        
        # Insight về khó khăn nhận thức
        completeness_audit = previous_results.get("completeness_audit", {})
        missing_items = completeness_audit.get("missing_items", [])
        
        if missing_items:
            insights.append(ProblemInsight(
                insight_type="COGNITIVE_GAP",
                content=f"Khoảng trống nhận thức: Thiếu {len(missing_items)} yếu tố quan trọng",
                depth_level=2,
                evidence=missing_items[:3],
                applications=["Bổ sung kiến thức nền", "Luyện tập kỹ năng còn yếu"],
                related_patterns=[],
                confidence=0.7
            ))
        
        return insights
    
    def extract_historical_insights(self, problem_data: Dict,
                                  previous_results: Dict) -> List[ProblemInsight]:
        """
        TRÍCH XUẤT INSIGHT LỊCH SỬ
        
        Returns:
            Danh sách insight lịch sử
        """
        
        insights = []
        
        # Insight về nguồn gốc bài toán
        pattern_recognition = previous_results.get("pattern_recognition", {})
        primary_pattern = pattern_recognition.get("primary_pattern")
        
        if primary_pattern:
            pattern_name = primary_pattern.get("pattern_name", "")
            
            historical_context = self._get_historical_context(pattern_name)
            if historical_context:
                insights.append(ProblemInsight(
                    insight_type="HISTORICAL_CONTEXT",
                    content=f"Bài toán thuộc dạng: {pattern_name}",
                    depth_level=1,
                    evidence=[historical_context],
                    applications=["Giới thiệu lịch sử phát triển", "Kết nối với kiến thức cổ điển"],
                    related_patterns=[pattern_name],
                    confidence=0.8
                ))
        
        # Insight về sự phát triển của phương pháp giải
        scenario_prediction = previous_results.get("scenario_prediction", {})
        elegant_variations = []
        
        for layer in ["layer1_algorithmic", "layer3_optimization"]:
            scenarios = scenario_prediction.get(layer, [])
            for scenario in scenarios:
                elegant_variations.extend(scenario.get("elegant_variations", []))
        
        if elegant_variations:
            insights.append(ProblemInsight(
                insight_type="METHOD_EVOLUTION",
                content=f"Phương pháp giải đã phát triển qua {len(elegant_variations)} biến thể",
                depth_level=3,
                evidence=elegant_variations[:2],
                applications=["Dạy lịch sử toán học", "Khuyến khích sáng tạo"],
                related_patterns=[],
                confidence=0.6
            ))
        
        return insights
    
    def extract_creative_insights(self, problem_data: Dict,
                                previous_results: Dict) -> List[ProblemInsight]:
        """
        TRÍCH XUẤT INSIGHT SÁNG TẠO
        
        Returns:
            Danh sách insight sáng tạo
        """
        
        insights = []
        
        # Insight về cách giải sáng tạo
        path_optimization = previous_results.get("path_optimization", {})
        optimal_path = path_optimization.get("optimal_path", {})
        
        if optimal_path and not optimal_path.get("is_current", True):
            insights.append(ProblemInsight(
                insight_type="CREATIVE_SOLUTION",
                content=f"Cách giải sáng tạo: {optimal_path.get('name', '')}",
                depth_level=3,
                evidence=[optimal_path.get("selection_reason", "")],
                applications=["Mở rộng tư duy", "Thiết kế bài tập nâng cao"],
                related_patterns=[],
                confidence=0.7
            ))
        
        # Insight về mở rộng bài toán
        scenario_prediction = previous_results.get("scenario_prediction", {})
        extension_scenarios = scenario_prediction.get("layer4_extension", [])
        
        for scenario in extension_scenarios[:2]:
            insights.append(ProblemInsight(
                insight_type="PROBLEM_EXTENSION",
                content=f"Mở rộng bài toán: {scenario.get('extension_type')}",
                depth_level=3,
                evidence=[scenario.get("description", "")],
                applications=["Thiết kế bài tập mở rộng", "Phát triển đề thi"],
                related_patterns=[],
                confidence=0.6
            ))
        
        return insights
    
    def synthesize_principles(self, all_insights: Dict) -> List[Dict]:
        """
        TỔNG HỢP CÁC INSIGHT THÀNH NGUYÊN TẮC
        
        Returns:
            Danh sách nguyên tắc tổng hợp
        """
        
        principles = []
        
        # Nguyên tắc từ insight toán học
        math_insights = all_insights.get("mathematical_insights", [])
        if math_insights:
            principles.append({
                "principle": "PATTERN_FIRST",
                "description": "Luôn nhận diện pattern trước khi giải",
                "source_insights": [insight.insight_type for insight in math_insights],
                "applicability": "HIGH"
            })
        
        # Nguyên tắc từ insight sư phạm
        pedagogical_insights = all_insights.get("pedagogical_insights", [])
        if pedagogical_insights:
            principles.append({
                "principle": "ANTICIPATE_ERRORS",
                "description": "Dự đoán và phòng ngừa lỗi trước khi chúng xảy ra",
                "source_insights": [insight.insight_type for insight in pedagogical_insights],
                "applicability": "MEDIUM"
            })
        
        # Nguyên tắc từ insight nhận thức
        cognitive_insights = all_insights.get("cognitive_insights", [])
        if cognitive_insights:
            principles.append({
                "principle": "ADAPT_TO_LEVEL",
                "description": "Điều chỉnh phương pháp theo mức độ tư duy của học sinh",
                "source_insights": [insight.insight_type for insight in cognitive_insights],
                "applicability": "HIGH"
            })
        
        return principles
    
    # ========== PHƯƠNG THỨC PHỤ TRỢ ==========
    
    def _assess_thinking_level(self, solution_text: str) -> str:
        """ĐÁNH GIÁ MỨC ĐỘ TƯ DUY"""
        
        text_lower = solution_text.lower()
        
        # Kiểm tra các dấu hiệu tư duy bậc cao
        high_level_indicators = [
            "tổng quát", "khái quát", "trường hợp", "giả sử", 
            "phản chứng", "quy nạp", "tương đương"
        ]
        
        low_level_indicators = [
            "tính", "thay số", "áp dụng", "công thức"
        ]
        
        high_count = sum(1 for indicator in high_level_indicators if indicator in text_lower)
        low_count = sum(1 for indicator in low_level_indicators if indicator in text_lower)
        
        if high_count > low_count:
            return "TƯ DUY BẬC CAO"
        elif high_count == low_count:
            return "TƯ DUY TRUNG BÌNH"
        else:
            return "TƯ DUY CƠ BẢN"
    
    def _get_historical_context(self, pattern_name: str) -> str:
        """LẤY NGỮ CẢNH LỊCH SỬ CHO PATTERN"""
        
        historical_map = {
            "HỆ_PHƯƠNG_TRÌNH_ĐỐI_XỨNG": "Phương pháp đặt S,P có từ thế kỷ 16",
            "PHƯƠNG_TRÌNH_CHỨA_CĂN_THỨC": "Bài toán căn thức xuất hiện từ thời Hy Lạp cổ đại",
            "CHỨNG_MINH_HAI_TAM_GIÁC_ĐỒNG_DẠNG": "Khái niệm đồng dạng do Thales phát hiện",
            "CHỨNG_MINH_BẤT_ĐẲNG_THỨC_BẰNG_AM_GM": "Bất đẳng thức AM-GM được chứng minh bởi Cauchy"
        }
        
        return historical_map.get(pattern_name, "Không có thông tin lịch sử cụ thể")


# ========== HOÀN THIỆN PHƯƠNG THỨC BỊ CẮT ==========

def _assess_insight_quality(self, results: Dict) -> float:
    """
    ĐÁNH GIÁ CHẤT LƯỢNG INSIGHT
    
    Tính điểm từ 0-100 dựa trên số lượng và độ sâu của insight
    """
    
    insight_synthesis = results.get("insight_synthesis", {})
    
    # Tổng hợp tất cả insight
    all_insights = []
    for category in ["mathematical_insights", "pedagogical_insights", 
                    "cognitive_insights", "historical_insights", 
                    "creative_insights"]:
        insights = insight_synthesis.get(category, [])
        if isinstance(insights, list):
            all_insights.extend(insights)
    
    if not all_insights:
        return 0.0
    
    # Tính điểm số lượng (tối đa 40 điểm)
    quantity_score = min(len(all_insights) * 4, 40)  # 10 insight = 40 điểm
    
    # Tính điểm độ sâu (tối đa 60 điểm)
    total_depth = 0
    valid_insights = 0
    
    for insight in all_insights:
        if hasattr(insight, 'depth_level'):
            total_depth += insight.depth_level
            valid_insights += 1
    
    if valid_insights > 0:
        avg_depth = total_depth / valid_insights
        depth_score = (avg_depth / 3) * 60  # depth_level max = 3
    else:
        depth_score = 0
    
    # Tổng điểm
    total_score = quantity_score + depth_score
    
    # Điều chỉnh dựa trên confidence
    total_confidence = 0
    for insight in all_insights:
        if hasattr(insight, 'confidence'):
            total_confidence += insight.confidence
    
    if valid_insights > 0:
        avg_confidence = total_confidence / valid_insights
        adjusted_score = total_score * avg_confidence
    else:
        adjusted_score = total_score * 0.7  # Mặc định
    
    return min(100.0, adjusted_score)


def _check_item_in_solution(self, item: str, solution_text: str) -> bool:
    """
    KIỂM TRA XEM CHECKLIST ITEM CÓ TRONG LỜI GIẢI KHÔNG
    """
    
    item_lower = item.lower()
    solution_lower = solution_text.lower()
    
    # Chuyển checklist item thành từ khóa tìm kiếm
    keywords = self._extract_keywords_from_item(item_lower)
    
    if not keywords:
        return False
    
    # Kiểm tra xem có đủ từ khóa không
    found_keywords = sum(1 for kw in keywords if kw in solution_lower)
    required_ratio = 0.7  # Cần 70% từ khóa xuất hiện
    
    return found_keywords >= len(keywords) * required_ratio


def _extract_keywords_from_item(self, item: str) -> List[str]:
    """
    TRÍCH XUẤT TỪ KHÓA TỪ CHECKLIST ITEM
    """
    
    # Loại bỏ từ dừng
    stop_words = {'cần', 'kiểm tra', 'xem', 'có', 'đã', 'chưa', 'nên', 'phải'}
    
    words = item.split()
    keywords = [word for word in words if word not in stop_words and len(word) > 1]
    
    return keywords


def _find_evidence(self, item: str, solution_text: str) -> str:
    """
    TÌM BẰNG CHỨNG CHO CHECKLIST ITEM TRONG LỜI GIẢI
    """
    
    keywords = self._extract_keywords_from_item(item.lower())
    solution_lines = solution_text.split('\n')
    
    for line in solution_lines:
        line_lower = line.lower()
        if any(keyword in line_lower for keyword in keywords):
            return line.strip()[:100]  # Trả về 100 ký tự đầu
    
    return "Không tìm thấy bằng chứng cụ thể"


# ========== TEST HOÀN THIỆN ==========

if __name__ == "__main__":
    """
    KIỂM TRA TOÀN BỘ DEEP MATHEMATICAL BRAIN
    """
    
    print("🧠 KIỂM TRA DEEP MATHEMATICAL BRAIN - HOÀN THIỆN")
    
    # Tạo MathematicalReflexChain
    reflex_chain = MathematicalReflexChain()
    
    # Tạo DeepMathematicalBrain
    brain = DeepMathematicalBrain(reflex_chain)
    
    # Dữ liệu test
    problem_data = {
        "problem_text": "Cho x, y > 0 thỏa mãn x + y = 1. Tìm giá trị nhỏ nhất của P = 1/x + 1/y.",
        "student_solution": "Bước 1: Ta có x + y = 1.\nBước 2: Áp dụng bất đẳng thức AM-GM: P = (x+y)(1/x+1/y) = 2 + y/x + x/y.\nBước 3: Ta có y/x + x/y ≥ 2 (theo AM-GM).\nBước 4: Suy ra P ≥ 4.\nBước 5: Vậy min P = 4 khi x = y = 1/2.",
        "context": "Toán lớp 9 - Bất đẳng thức",
        "expected_outcome": "P ≥ 4, min P = 4"
    }
    
    print("\n🔍 BẮT ĐẦU PHÂN TÍCH SÂU...")
    
    try:
        # Phân tích sâu
        results = brain.analyze_problem_deeply(problem_data)
        
        print("\n✅ PHÂN TÍCH THÀNH CÔNG!")
        print(f"- Tổng số insight: {len(results.get('insight_synthesis', {}).get('mathematical_insights', []))}")
        print(f"- Điểm chất lượng insight: {results.get('overall_assessment', {}).get('insight_quality', 0):.1f}")
        print(f"- Đánh giá tổng thể: {results.get('overall_assessment', {}).get('rating_level', 'CHƯA XÁC ĐỊNH')}")
        
        # Kiểm tra từng module
        print("\n🧩 KIỂM TRA CÁC MODULE:")
        
        # StepAnalyzer
        analyzer = StepAnalyzer()
        steps = analyzer.analyze_steps(problem_data["student_solution"])
        print(f"✓ StepAnalyzer: Phân tích được {len(steps)} bước")
        
        # LogicChainBuilder
        builder = LogicChainBuilder()
        chain = builder.build_chain(steps)
        print(f"✓ LogicChainBuilder: Xây dựng chuỗi với {len(chain.steps)} bước, coherence={chain.overall_coherence:.2f}")
        
        # SolutionOptimizer
        optimizer = SolutionOptimizer()
        current_path = optimizer.analyze_current_path(problem_data["student_solution"])
        print(f"✓ SolutionOptimizer: Điểm hiện tại = {current_path['total_score']:.2f}")
        
        # InsightSynthesizer
        synthesizer = InsightSynthesizer()
        insights = synthesizer.extract_mathematical_insights(problem_data, results)
        print(f"✓ InsightSynthesizer: Trích xuất được {len(insights)} insight toán học")
        
        print("\n🎯 DEEP MATHEMATICAL BRAIN ĐÃ HOẠT ĐỘNG HOÀN CHỈNH!")
        
    except Exception as e:
        print(f"\n❌ LỖI TRONG QUÁ TRÌNH KIỂM TRA: {e}")
        import traceback
        traceback.print_exc()      

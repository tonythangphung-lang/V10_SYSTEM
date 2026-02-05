"""
DEEP REASONING INTEGRATION LAYER
Tích hợp Deep Mathematical Brain với Super Brain V12

Tinh Hoa 29-31: Neural-Symbolic Integration + Cross-Problem Generalization + Self-Learning Brain
"""

import sys
import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

# Import V12 modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from core.adn_solver import ADN_Solver, ADNSolution
    from core.reader_5_passes import Reader5Passes
    from core.reconstructor import StudentThinkingReconstructor, Step
    from core.error_detector import EnhancedErrorDetector, ErrorEvidence, StudentStep, ADNStep
    from core.fair_scorer import FairScorer
    from core.latex_generator import LaTeXGenerator
    from core.trí_tâm_v10_engine import TríTâmV10Engine
except ImportError as e:
    print(f"⚠️ Lỗi import V12 modules: {e}")
    print("⚠️ Đảm bảo V12 modules đã được cài đặt")

# Import Deep Reasoning Engine
try:
    from core.deep_reasoning.mathematical_reflex_chain import MathematicalReflexChain, MathematicalWrinkle
    from core.deep_reasoning.deep_mathematical_brain import DeepMathematicalBrain
except ImportError as e:
    print(f"⚠️ Lỗi import Deep Reasoning: {e}")
    print("⚠️ Đảm bảo Deep Reasoning Engine đã được cài đặt")


@dataclass
class EnhancedStudentAnalysis:
    """Phân tích học sinh nâng cao với Deep Reasoning"""
    v12_analysis: Dict  # Kết quả từ Reader5Passes
    deep_reasoning_analysis: Dict  # Kết quả từ DeepMathematicalBrain
    integrated_insights: List[Dict]  # Insight tích hợp
    confidence_score: float  # Độ tin cậy tổng hợp


@dataclass
class EnhancedErrorDetection:
    """Phát hiện lỗi nâng cao"""
    v12_errors: List[ErrorEvidence]  # Lỗi từ V12 ErrorDetector
    deep_reasoning_predictions: List[Dict]  # Dự đoán lỗi từ Deep Reasoning
    hidden_logical_gaps: List[Dict]  # Lỗ hổng logic ẩn
    optimization_suggestions: List[Dict]  # Đề xuất tối ưu


@dataclass
class EnhancedScoring:
    """Chấm điểm nâng cao"""
    v12_score: Dict  # Điểm từ V12 FairScorer
    deep_reasoning_quality: Dict  # Đánh giá chất lượng từ Deep Reasoning
    final_adjusted_score: float  # Điểm đã điều chỉnh
    adjustment_reasons: List[str]  # Lý do điều chỉnh


class DeepReasoningIntegration:
    """
    LỚP TÍCH HỢP DEEP REASONING VỚI SUPER BRAIN V12
    
    Triết lý: Giữ nguyên pipeline V12, bổ sung insight sâu từ Deep Reasoning
    Tinh Hoa 29-31: Neural-Symbolic Integration, Cross-Problem Generalization, Self-Learning
    """
    
    def __init__(self, v12_config_path: str = "./config/v12_config.json"):
        """
        KHỞI TẠO HỆ THỐNG TÍCH HỢP
        
        Args:
            v12_config_path: Đường dẫn đến config của V12
        """
        
        print("🧠 KHỞI TẠO DEEP REASONING INTEGRATION LAYER...")
        
        # Khởi tạo V12 modules
        self.v12_modules = self._initialize_v12_modules()
        
        # Khởi tạo Deep Reasoning Engine
        self.deep_reasoning_engine = self._initialize_deep_reasoning()
        
        # Khởi tạo Trí Tâm V10 Engine (tiền xử lý)
        self.trí_tâm_v10 = TríTâmV10Engine()
        
        # Cấu hình tích hợp
        self.integration_config = {
            "use_deep_reasoning_for_analysis": True,
            "use_deep_reasoning_for_error_prediction": True,
            "use_deep_reasoning_for_optimization": True,
            "confidence_threshold": 0.7,
            "max_insights_to_inject": 5
        }
        
        print("✅ DEEP REASONING INTEGRATION ĐÃ SẴN SÀNG!")
    
    def _initialize_v12_modules(self) -> Dict:
        """KHỞI TẠO TẤT CẢ MODULE V12"""
        
        print("  🔧 Khởi tạo V12 modules...")
        
        modules = {}
        
        try:
            # Module 0: Trí Tâm V10 Engine (đã khởi tạo riêng)
            # Module 1: ADN Solver
            modules["adn_solver"] = ADN_Solver(knowledge_path="./knowledge/")
            
            # Module 2: Reader 5 Passes
            modules["reader_5_passes"] = Reader5Passes()
            
            # Module 3: Reconstructor
            modules["reconstructor"] = StudentThinkingReconstructor()
            
            # Module 4: Error Detector
            modules["error_detector"] = EnhancedErrorDetector(
                rubric_path="./knowledge/DANH_MUC_LOI_V2.8.1.json"
            )
            
            # Module 5: Fair Scorer
            modules["fair_scorer"] = FairScorer()
            
            # Module 6: LaTeX Generator
            modules["latex_generator"] = LaTeXGenerator(
                template_path="./knowledge/main.tex"
            )
            
            print(f"  ✅ Đã khởi tạo {len(modules)} module V12")
            
        except Exception as e:
            print(f"  ❌ Lỗi khởi tạo V12 modules: {e}")
            # Fallback: tạo mock modules nếu cần
            modules = self._create_mock_v12_modules()
        
        return modules
    
    def _initialize_deep_reasoning(self) -> DeepMathematicalBrain:
        """KHỞI TẠO DEEP REASONING ENGINE"""
        
        print("  🧠 Khởi tạo Deep Reasoning Engine...")
        
        try:
            # Tạo Mathematical Reflex Chain
            reflex_chain = MathematicalReflexChain(
                experience_db_path="./knowledge/experience_database.json"
            )
            
            # Tạo Deep Mathematical Brain
            deep_reasoning = DeepMathematicalBrain(reflex_chain)
            
            print("  ✅ Deep Reasoning Engine đã sẵn sàng")
            return deep_reasoning
            
        except Exception as e:
            print(f"  ❌ Lỗi khởi tạo Deep Reasoning: {e}")
            raise
    
    def _create_mock_v12_modules(self) -> Dict:
        """TẠO MOCK MODULES NẾU KHÔNG THỂ KHỞI TẠO THẬT"""
        
        print("  ⚠️ Tạo mock V12 modules...")
        
        class MockModule:
            def __init__(self, name):
                self.name = name
            
            def __call__(self, *args, **kwargs):
                return {"status": "MOCK", "module": self.name}
        
        return {
            "adn_solver": MockModule("ADN_Solver"),
            "reader_5_passes": MockModule("Reader5Passes"),
            "reconstructor": MockModule("Reconstructor"),
            "error_detector": MockModule("ErrorDetector"),
            "fair_scorer": MockModule("FairScorer"),
            "latex_generator": MockModule("LaTeXGenerator")
        }
    
    def enhanced_grading_pipeline(self, 
                                 problem_image_path: str,
                                 student_solution_image_path: str,
                                 teacher_notes: Optional[List[str]] = None) -> Dict:
        """
        PIPELINE CHẤM ĐIỂM NÂNG CAO: V12 + DEEP REASONING
        
        Quy trình:
        1. Tiền xử lý với Trí Tâm V10
        2. Phân tích sâu với Deep Reasoning
        3. Chạy pipeline V12 với insight bổ sung
        4. Tích hợp kết quả và xuất báo cáo nâng cao
        
        Args:
            problem_image_path: Đường dẫn ảnh đề bài
            student_solution_image_path: Đường dẫn ảnh bài làm học sinh
            teacher_notes: Ghi chú của giáo viên (nếu có)
            
        Returns:
            Báo cáo chấm điểm nâng cao
        """
        
        print("\n" + "="*70)
        print("🚀 BẮT ĐẦU PIPELINE CHẤM ĐIỂM NÂNG CAO: V12 + DEEP REASONING")
        print("="*70)
        
        # BƯỚC 0: TIỀN XỬ LÝ VỚI TRÍ TÂM V10
        print("\n📝 BƯỚC 0: Tiền xử lý với Trí Tâm V10")
        processed_data = self._preprocess_with_v10(
            problem_image_path, 
            student_solution_image_path
        )
        
        # BƯỚC 1: PHÂN TÍCH SÂU VỚI DEEP REASONING
        print("\n🧠 BƯỚC 1: Phân tích sâu với Deep Reasoning")
        deep_analysis = self._deep_analysis_phase(processed_data)
        
        # BƯỚC 2: CHẠY PIPELINE V12 VỚI INSIGHT BỔ SUNG
        print("\n⚡ BƯỚC 2: Chạy Super Brain V12 với insight bổ sung")
        v12_results = self._v12_pipeline_with_enhancements(
            processed_data, 
            deep_analysis,
            teacher_notes
        )
        
        # BƯỚC 3: TÍCH HỢP KẾT QUẢ
        print("\n🔗 BƯỚC 3: Tích hợp kết quả V12 + Deep Reasoning")
        integrated_results = self._integrate_results(
            v12_results, 
            deep_analysis
        )
        
        # BƯỚC 4: XUẤT BÁO CÁO NÂNG CAO
        print("\n📊 BƯỚC 4: Xuất báo cáo nâng cao")
        final_report = self._generate_enhanced_report(integrated_results)
        
        print("\n" + "="*70)
        print("✅ HOÀN THÀNH PIPELINE CHẤM ĐIỂM NÂNG CAO")
        print("="*70)
        
        return final_report
    
    def _preprocess_with_v10(self, 
                            problem_image_path: str,
                            student_solution_image_path: str) -> Dict:
        """
        TIỀN XỬ LÝ VỚI TRÍ TÂM V10 ENGINE
        
        Xử lý OCR, sửa lỗi toán học, chuẩn hóa văn bản
        """
        
        print("  🔍 Xử lý OCR với Trí Tâm V10...")
        
        processed = {}
        
        try:
            # Xử lý đề bài
            problem_result = self.trí_tâm_v10.process_student_work(problem_image_path)
            processed["problem_text"] = problem_result["final_text"]
            processed["problem_confidence"] = problem_result["confidence"]
            
            # Xử lý bài làm học sinh
            solution_result = self.trí_tâm_v10.process_student_work(student_solution_image_path)
            processed["student_solution_text"] = solution_result["final_text"]
            processed["solution_confidence"] = solution_result["confidence"]
            
            print(f"  ✅ Đã xử lý: Đề bài ({processed['problem_confidence']:.1%}), "
                  f"Bài làm ({processed['solution_confidence']:.1%})")
            
        except Exception as e:
            print(f"  ❌ Lỗi tiền xử lý: {e}")
            # Fallback: giả định text đã được OCR trước
            processed = {
                "problem_text": "[Đề bài chưa được OCR]",
                "student_solution_text": "[Bài làm chưa được OCR]",
                "problem_confidence": 0.5,
                "solution_confidence": 0.5
            }
        
        return processed
    
    def _deep_analysis_phase(self, processed_data: Dict) -> Dict:
        """
        PHÂN TÍCH SÂU VỚI DEEP MATHEMATICAL BRAIN
        
        Sử dụng 7 bước phân tích sâu để hiểu bài toán và bài làm
        """
        
        if not self.integration_config["use_deep_reasoning_for_analysis"]:
            print("  ⏩ Bỏ qua Deep Reasoning (config)")
            return {"status": "SKIPPED"}
        
        try:
            # Chuẩn bị dữ liệu cho Deep Reasoning
            problem_data = {
                "problem_text": processed_data["problem_text"],
                "student_solution": processed_data["student_solution_text"],
                "context": "Toán THCS - Tích hợp V12 + Deep Reasoning",
                "teacher_notes": [],
                "expected_outcome": None
            }
            
            print("  🔬 Thực hiện phân tích sâu 7 bước...")
            
            # Thực hiện phân tích sâu
            deep_analysis = self.deep_reasoning_engine.analyze_problem_deeply(problem_data)
            
            # Đánh giá chất lượng phân tích
            analysis_quality = self._evaluate_deep_analysis_quality(deep_analysis)
            
            print(f"  ✅ Phân tích sâu hoàn tất: {analysis_quality}")
            
            return {
                "status": "SUCCESS",
                "analysis_results": deep_analysis,
                "analysis_quality": analysis_quality,
                "key_insights": self._extract_key_insights(deep_analysis)
            }
            
        except Exception as e:
            print(f"  ❌ Lỗi phân tích sâu: {e}")
            return {
                "status": "ERROR",
                "error": str(e),
                "analysis_results": {},
                "analysis_quality": "LOW"
            }
    
    def _v12_pipeline_with_enhancements(self,
                                       processed_data: Dict,
                                       deep_analysis: Dict,
                                       teacher_notes: Optional[List[str]]) -> Dict:
        """
        CHẠY PIPELINE V12 VỚI INSIGHT TỪ DEEP REASONING
        
        Bổ sung insight sâu vào từng bước của V12
        """
        
        print("  ⚡ Chạy Super Brain V12 với enhancements...")
        
        results = {}
        
        # BƯỚC V12-1: ADN SOLVER - Tự giải đề
        print("    📚 Bước 1: ADN Solver - Tự giải đề")
        adn_solution = self._enhanced_adn_solving(
            processed_data["problem_text"],
            deep_analysis
        )
        results["adn_solution"] = adn_solution
        
        # BƯỚC V12-2: READER 5 PASSES - Đọc bài học sinh
        print("    👁️ Bước 2: Reader 5 Passes - Đọc bài học sinh")
        student_analysis = self._enhanced_student_analysis(
            processed_data["student_solution_text"],
            deep_analysis,
            teacher_notes
        )
        results["student_analysis"] = student_analysis
        
        # BƯỚC V12-3: RECONSTRUCTOR - Tái hiện tư duy
        print("    🧩 Bước 3: Reconstructor - Tái hiện tư duy")
        reconstruction = self._enhanced_reconstruction(
            student_analysis,
            adn_solution,
            deep_analysis
        )
        results["reconstruction"] = reconstruction
        
        # BƯỚC V12-4: ERROR DETECTOR - Phát hiện lỗi
        print("    🔍 Bước 4: Error Detector - Phát hiện lỗi")
        error_detection = self._enhanced_error_detection(
            reconstruction["steps"],
            adn_solution,
            deep_analysis
        )
        results["error_detection"] = error_detection
        
        # BƯỚC V12-5: FAIR SCORER - Tính điểm công bằng
        print("    ⚖️ Bước 5: Fair Scorer - Tính điểm công bằng")
        scoring = self._enhanced_scoring(
            reconstruction["steps"],
            error_detection["errors"],
            deep_analysis
        )
        results["scoring"] = scoring
        
        # BƯỚC V12-6: LATEX GENERATOR - Xuất báo cáo
        print("    📄 Bước 6: LaTeX Generator - Xuất báo cáo")
        latex_report = self._generate_latex_report(results, deep_analysis)
        results["latex_report"] = latex_report
        
        print("  ✅ Pipeline V12 hoàn tất với enhancements")
        
        return results
    
    def _integrate_results(self, v12_results: Dict, deep_analysis: Dict) -> Dict:
        """
        TÍCH HỢP KẾT QUẢ V12 VÀ DEEP REASONING
        
        Tạo báo cáo thống nhất với insight từ cả hai hệ thống
        """
        
        print("  🔄 Tích hợp kết quả V12 + Deep Reasoning...")
        
        integrated = {
            "v12_results": v12_results,
            "deep_reasoning_analysis": deep_analysis.get("analysis_results", {}),
            "integration_summary": self._create_integration_summary(v12_results, deep_analysis),
            "enhanced_insights": self._combine_insights(v12_results, deep_analysis),
            "final_recommendations": self._generate_final_recommendations(v12_results, deep_analysis),
            "system_confidence": self._calculate_system_confidence(v12_results, deep_analysis)
        }
        
        # Thêm thông tin phiên bản
        integrated["version_info"] = {
            "v12_version": "Super Brain V12.0",
            "deep_reasoning_version": "Deep Reasoning V1.0",
            "integration_layer_version": "1.0",
            "trí_tâm_v10_version": "Mathematical Reasoning ZeroCost"
        }
        
        print("  ✅ Đã tích hợp kết quả")
        
        return integrated
    
    def _generate_enhanced_report(self, integrated_results: Dict) -> Dict:
        """
        TẠO BÁO CÁO NÂNG CAO
        
        Bao gồm cả thông tin V12 và Deep Reasoning
        """
        
        print("  📊 Tạo báo cáo nâng cao...")
        
        report = {
            "executive_summary": self._create_executive_summary(integrated_results),
            "student_performance": self._create_student_performance_section(integrated_results),
            "deep_analysis_insights": self._create_deep_analysis_section(integrated_results),
            "error_analysis": self._create_error_analysis_section(integrated_results),
            "learning_recommendations": self._create_learning_recommendations(integrated_results),
            "teacher_guidance": self._create_teacher_guidance(integrated_results),
            "appendix": {
                "v12_detailed_results": integrated_results.get("v12_results", {}),
                "deep_reasoning_details": integrated_results.get("deep_reasoning_analysis", {}),
                "integration_metrics": integrated_results.get("integration_summary", {})
            }
        }
        
        # Đánh giá tổng thể
        report["overall_assessment"] = self._create_overall_assessment(integrated_results)
        
        print("  ✅ Đã tạo báo cáo nâng cao")
        
        return report
    
    # ========== CÁC PHƯƠNG THỨC TĂNG CƯỜNG V12 ==========
    
    def _enhanced_adn_solving(self, problem_text: str, deep_analysis: Dict) -> Dict:
        """ADN SOLVER NÂNG CAO VỚI INSIGHT TỪ DEEP REASONING"""
        
        try:
            # Giải với ADN Solver gốc
            adn_solution = self.v12_modules["adn_solver"].solve(problem_text)
            
            # Bổ sung insight từ Deep Reasoning
            if deep_analysis.get("status") == "SUCCESS":
                pattern_recognition = deep_analysis.get("analysis_results", {}).get("pattern_recognition", {})
                scenario_prediction = deep_analysis.get("analysis_results", {}).get("scenario_prediction", {})
                
                enhanced_solution = {
                    **adn_solution.__dict__ if hasattr(adn_solution, "__dict__") else adn_solution,
                    "deep_reasoning_enhancements": {
                        "recognized_patterns": pattern_recognition.get("all_patterns", []),
                        "predicted_scenarios": scenario_prediction.get("layer1_algorithmic", []),
                        "primary_pattern": pattern_recognition.get("primary_pattern"),
                        "recommended_scenario": scenario_prediction.get("recommended_primary_scenario")
                    }
                }
                
                return enhanced_solution
            
            return adn_solution
            
        except Exception as e:
            print(f"    ❌ Lỗi Enhanced ADN Solving: {e}")
            return {"error": str(e)}
    
    def _enhanced_student_analysis(self, 
                                  solution_text: str, 
                                  deep_analysis: Dict,
                                  teacher_notes: Optional[List[str]]) -> Dict:
        """READER 5 PASSES NÂNG CAO"""
        
        try:
            # Sử dụng Reader 5 Passes gốc
            student_analysis = self.v12_modules["reader_5_passes"].read_student_work(
                images=[],  # Giả sử đã có text từ OCR
                ocr_text=solution_text,
                teacher_marks=teacher_notes
            )
            
            # Bổ sung từ Deep Reasoning
            if deep_analysis.get("status") == "SUCCESS":
                logic_chain = deep_analysis.get("analysis_results", {}).get("logic_chain_analysis", {})
                completeness_audit = deep_analysis.get("analysis_results", {}).get("completeness_audit", {})
                
                enhanced_analysis = {
                    **student_analysis,
                    "deep_reasoning_enhancements": {
                        "logic_chain_analysis": logic_chain,
                        "completeness_audit": completeness_audit,
                        "hidden_gaps": logic_chain.get("hidden_gaps", []),
                        "overall_coherence": logic_chain.get("overall_coherence_score", 0)
                    }
                }
                
                return enhanced_analysis
            
            return student_analysis
            
        except Exception as e:
            print(f"    ❌ Lỗi Enhanced Student Analysis: {e}")
            return {"error": str(e)}
    
    def _enhanced_reconstruction(self, 
                                student_analysis: Dict,
                                adn_solution: Dict,
                                deep_analysis: Dict) -> Dict:
        """RECONSTRUCTOR NÂNG CAO"""
        
        try:
            # Sử dụng Reconstructor gốc
            reconstruction = self.v12_modules["reconstructor"].reconstruct(
                student_analysis,
                adn_solution
            )
            
            # Bổ sung từ Deep Reasoning
            if deep_analysis.get("status") == "SUCCESS":
                step_analyses = deep_analysis.get("analysis_results", {}).get("logic_chain_analysis", {}).get("step_analyses", [])
                
                # Chuyển đổi StepAnalysis của Deep Reasoning sang Step của V12
                enhanced_steps = []
                if step_analyses:
                    for step_analysis in step_analyses:
                        step = Step(
                            step_num=step_analysis.step_number,
                            title=f"Bước {step_analysis.step_number}",
                            content=step_analysis.cleaned_content,
                            standard_score=step_analysis.quality_score * 10,  # Chuyển về thang 10
                            has_figure=any("hình" in step_analysis.cleaned_content.lower() for _ in [True]),
                            has_condition=any(assumption for assumption in step_analysis.assumptions_made),
                            has_unit=any(unit in step_analysis.cleaned_content for unit in ["cm", "m", "km", "°"]),
                            has_conclusion=step_analysis.step_number == len(step_analyses)
                        )
                        enhanced_steps.append(step)
                
                enhanced_reconstruction = {
                    **reconstruction,
                    "deep_reasoning_enhanced_steps": enhanced_steps,
                    "step_quality_analysis": [
                        {
                            "step": step.step_number,
                            "quality_score": step_analysis.quality_score,
                            "completeness": step_analysis.completeness_status,
                            "issues": step_analysis.potential_issues
                        }
                        for step_analysis in step_analyses
                    ]
                }
                
                return enhanced_reconstruction
            
            return reconstruction
            
        except Exception as e:
            print(f"    ❌ Lỗi Enhanced Reconstruction: {e}")
            return {"error": str(e)}
    
    def _enhanced_error_detection(self, 
                                 student_steps: List[Step],
                                 adn_solution: Dict,
                                 deep_analysis: Dict) -> Dict:
        """ERROR DETECTOR NÂNG CAO"""
        
        try:
            # Chuyển đổi Step sang StudentStep (nếu cần)
            student_step_objects = []
            for step in student_steps:
                student_step = StudentStep(
                    step_num=step.step_num,
                    content=step.content,
                    standard_score=step.standard_score,
                    has_figure=step.has_figure,
                    has_condition=step.has_condition,
                    has_unit=step.has_unit,
                    has_conclusion=step.has_conclusion,
                    reasoning_quality=0.7  # Giả định
                )
                student_step_objects.append(student_step)
            
            # Chuyển đổi ADN solution sang ADNStep
            adn_step_objects = []
            if isinstance(adn_solution, dict) and "steps" in adn_solution:
                for step in adn_solution["steps"]:
                    adn_step = ADNStep(
                        step_num=step.get("step", 0),
                        content=step.get("content", ""),
                        required_figure="hình" in step.get("content", "").lower(),
                        required_condition="điều kiện" in step.get("content", "").lower(),
                        required_unit=any(unit in step.get("content", "") for unit in ["cm", "m", "km"]),
                        required_reasoning=["logic"] if "vì" in step.get("content", "").lower() else []
                    )
                    adn_step_objects.append(adn_step)
            
            # Sử dụng Error Detector gốc
            error_detection = self.v12_modules["error_detector"].detect_errors(
                student_step_objects,
                adn_step_objects
            )
            
            # Bổ sung từ Deep Reasoning
            if deep_analysis.get("status") == "SUCCESS":
                error_predictions = deep_analysis.get("analysis_results", {}).get("scenario_prediction", {}).get("layer2_error", [])
                hidden_gaps = deep_analysis.get("analysis_results", {}).get("logic_chain_analysis", {}).get("hidden_gaps", [])
                
                enhanced_errors = []
                for error in error_detection.get("errors", []):
                    # Tìm error prediction tương ứng
                    matching_prediction = next(
                        (pred for pred in error_predictions 
                         if pred.get("error_type") == error.error_code[:2]),
                        None
                    )
                    
                    if matching_prediction:
                        enhanced_error = ErrorEvidence(
                            error_code=error.error_code,
                            step_num=error.step_num,
                            title=f"{error.title} (Dự báo: {matching_prediction.get('probability', 0):.1%})",
                            location=error.location,
                            student_text=error.student_text,
                            expected_text=error.expected_text,
                            deduction=error.deduction,
                            confidence=error.confidence * matching_prediction.get("probability", 0.5),
                            ocr_uncertain=error.ocr_uncertain,
                            is_conceptual=error.is_conceptual,
                            is_propagated=error.is_propagated,
                            evidence_chain=error.evidence_chain + [f"Dự báo từ Deep Reasoning: {matching_prediction.get('description', '')}"],
                            red_team_votes=error.red_team_votes
                        )
                        enhanced_errors.append(enhanced_error)
                    else:
                        enhanced_errors.append(error)
                
                enhanced_detection = {
                    **error_detection,
                    "errors": enhanced_errors,
                    "deep_reasoning_predictions": error_predictions,
                    "hidden_logical_gaps": hidden_gaps
                }
                
                return enhanced_detection
            
            return error_detection
            
        except Exception as e:
            print(f"    ❌ Lỗi Enhanced Error Detection: {e}")
            return {"error": str(e)}
    
    def _enhanced_scoring(self,
                         student_steps: List[Step],
                         errors: List[ErrorEvidence],
                         deep_analysis: Dict) -> Dict:
        """FAIR SCORER NÂNG CAO"""
        
        try:
            # Chuyển đổi Step sang StudentStep
            student_step_objects = []
            for step in student_steps:
                student_step = StudentStep(
                    step_num=step.step_num,
                    content=step.content,
                    standard_score=step.standard_score,
                    has_figure=step.has_figure,
                    has_condition=step.has_condition,
                    has_unit=step.has_unit,
                    has_conclusion=step.has_conclusion,
                    reasoning_quality=0.7
                )
                student_step_objects.append(student_step)
            
            # Sử dụng Fair Scorer gốc
            scoring = self.v12_modules["fair_scorer"].calculate_score(
                student_step_objects,
                errors,
                bonuses=[]
            )
            
            # Bổ sung từ Deep Reasoning
            if deep_analysis.get("status") == "SUCCESS":
                overall_assessment = deep_analysis.get("analysis_results", {}).get("overall_assessment", {})
                chain_quality = deep_analysis.get("analysis_results", {}).get("logic_chain_analysis", {}).get("quality_assessment", {})
                
                # Điều chỉnh điểm dựa trên chất lượng chuỗi logic
                base_score = scoring.get("total_score", 0)
                coherence_score = chain_quality.get("overall_score", 50) / 100  # Chuẩn hóa về 0-1
                
                # Nếu coherence thấp, giảm điểm
                if coherence_score < 0.6:
                    adjustment = - (0.6 - coherence_score) * 2  # Giảm tối đa 0.8 điểm
                    adjusted_score = max(0, base_score + adjustment)
                else:
                    adjusted_score = base_score
                
                enhanced_scoring = {
                    **scoring,
                    "deep_reasoning_enhancements": {
                        "original_score": base_score,
                        "adjusted_score": adjusted_score,
                        "adjustment_reason": f"Điều chỉnh dựa trên độ mạch lạc logic ({coherence_score:.1%})",
                        "chain_quality_assessment": chain_quality,
                        "overall_analysis_quality": overall_assessment.get("overall_rating", 0)
                    },
                    "total_score": adjusted_score
                }
                
                return enhanced_scoring
            
            return scoring
            
        except Exception as e:
            print(f"    ❌ Lỗi Enhanced Scoring: {e}")
            return {"error": str(e)}
    
    def _generate_latex_report(self, v12_results: Dict, deep_analysis: Dict) -> str:
        """TẠO BÁO CÁO LATEX VỚI THÔNG TIN NÂNG CAO"""
        
        try:
            # Chuẩn bị dữ liệu cho LaTeX Generator
            # (Trong thực tế cần có dữ liệu nhiều học sinh)
            sample_students = [{
                "name": "Học sinh Mẫu",
                "score": v12_results.get("scoring", {}),
                "steps": v12_results.get("reconstruction", {}).get("steps", []),
                "errors": v12_results.get("error_detection", {}).get("errors", []),
                "bonuses": [],
                "pedagogical_feedback": {
                    "strengths": ["Có sử dụng Deep Reasoning insights"],
                    "advice": ["Tiếp tục phát huy"],
                    "encouragement": "Rất tốt!"
                }
            }]
            
            adn_solution = v12_results.get("adn_solution", {})
            class_stats = {
                "total_students": 1,
                "average_score": v12_results.get("scoring", {}).get("total_score", 0),
                "max_score": v12_results.get("scoring", {}).get("total_score", 0),
                "min_score": v12_results.get("scoring", {}).get("total_score", 0),
                "pass_rate": 100 if v12_results.get("scoring", {}).get("total_score", 0) >= 5 else 0,
                "most_common_error": "Không có"
            }
            
            # Thêm phần Deep Reasoning vào LaTeX template
            latex_content = self.v12_modules["latex_generator"].generate(
                sample_students,
                adn_solution,
                class_stats
            )
            
            # Bổ sung phần Deep Reasoning
            if deep_analysis.get("status") == "SUCCESS":
                deep_reasoning_section = self._create_latex_deep_reasoning_section(deep_analysis)
                
                # Chèn vào trước \end{document}
                if "\\end{document}" in latex_content:
                    latex_content = latex_content.replace(
                        "\\end{document}",
                        deep_reasoning_section + "\n\\end{document}"
                    )
            
            return latex_content
            
        except Exception as e:
            print(f"    ❌ Lỗi Generate LaTeX Report: {e}")
            return f"% Lỗi tạo báo cáo LaTeX: {e}"
    
    # ========== PHƯƠNG THỨC PHỤ TRỢ TÍCH HỢP ==========
    
    def _evaluate_deep_analysis_quality(self, deep_analysis: Dict) -> str:
        """ĐÁNH GIÁ CHẤT LƯỢNG PHÂN TÍCH SÂU"""
        
        if not deep_analysis or "analysis_results" not in deep_analysis:
            return "LOW"
        
        results = deep_analysis["analysis_results"]
        
        # Kiểm tra các thành phần quan trọng
        essential_components = [
            "surface_scan",
            "pattern_recognition", 
            "scenario_prediction",
            "insight_synthesis"
        ]
        
        present_components = sum(1 for comp in essential_components if comp in results)
        completeness = present_components / len(essential_components)
        
        if completeness >= 0.8:
            return "HIGH"
        elif completeness >= 0.6:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _extract_key_insights(self, deep_analysis: Dict) -> List[Dict]:
        """TRÍCH XUẤT INSIGHT QUAN TRỌNG TỪ DEEP ANALYSIS"""
        
        insights = []
        
        if deep_analysis.get("status") != "SUCCESS":
            return insights
        
        results = deep_analysis.get("analysis_results", {})
        
        # Insight từ pattern recognition
        pattern_recognition = results.get("pattern_recognition", {})
        if pattern_recognition.get("primary_pattern"):
            insights.append({
                "type": "PATTERN",
                "content": f"Pattern chính: {pattern_recognition['primary_pattern'].get('pattern_name')}",
                "confidence": pattern_recognition['primary_pattern'].get('match_score', 0)
            })
        
        # Insight từ scenario prediction
        scenario_prediction = results.get("scenario_prediction", {})
        if scenario_prediction.get("recommended_primary_scenario"):
            insights.append({
                "type": "SCENARIO",
                "content": f"Kịch bản đề xuất: {scenario_prediction['recommended_primary_scenario'].get('name')}",
                "confidence": scenario_prediction.get("prediction_confidence", {}).get("overall_confidence", 0)
            })
        
        # Insight từ logic chain
        logic_chain = results.get("logic_chain_analysis", {})
        if logic_chain.get("overall_coherence_score"):
            insights.append({
                "type": "LOGIC",
                "content": f"Độ mạch lạc logic: {logic_chain['overall_coherence_score']:.1%}",
                "confidence": logic_chain.get("quality_assessment", {}).get("overall_score", 0) / 100
            })
        
        return insights[:self.integration_config["max_insights_to_inject"]]
    
    def _create_integration_summary(self, v12_results: Dict, deep_analysis: Dict) -> Dict:
        """TẠO TÓM TẮT TÍCH HỢP"""
        
        v12_score = v12_results.get("scoring", {}).get("total_score", 0)
        deep_quality = deep_analysis.get("analysis_quality", "LOW")
        
        quality_map = {"HIGH": 0.9, "MEDIUM": 0.7, "LOW": 0.5, "ERROR": 0.3}
        deep_confidence = quality_map.get(deep_quality, 0.5)
        
        return {
            "v12_score": v12_score,
            "deep_reasoning_quality": deep_quality,
            "deep_reasoning_confidence": deep_confidence,
            "integration_success": deep_analysis.get("status") == "SUCCESS",
            "insights_injected": len(deep_analysis.get("key_insights", [])),
            "enhancement_level": self._calculate_enhancement_level(v12_results, deep_analysis)
        }
    
    def _combine_insights(self, v12_results: Dict, deep_analysis: Dict) -> List[Dict]:
        """KẾT HỢP INSIGHT TỪ V12 VÀ DEEP REASONING"""
        
        combined = []
        
        # Insight từ V12
        v12_scoring = v12_results.get("scoring", {})
        if v12_scoring:
            combined.append({
                "source": "V12",
                "type": "SCORING",
                "content": f"Điểm V12: {v12_scoring.get('total_score', 0):.2f}/10.0",
                "priority": "HIGH"
            })
        
        # Insight từ Deep Reasoning
        deep_insights = deep_analysis.get("key_insights", [])
        for insight in deep_insights:
            combined.append({
                "source": "DeepReasoning",
                "type": insight.get("type", "GENERAL"),
                "content": insight.get("content", ""),
                "confidence": insight.get("confidence", 0),
                "priority": "MEDIUM"
            })
        
        # Sắp xếp theo priority
        priority_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
        combined.sort(key=lambda x: priority_order.get(x.get("priority", "LOW"), 2))
        
        return combined
    
    def _generate_final_recommendations(self, v12_results: Dict, deep_analysis: Dict) -> List[str]:
        """TẠO ĐỀ XUẤT CUỐI CÙNG"""
        
        recommendations = []
        
        # Từ V12
        v12_score = v12_results.get("scoring", {}).get("total_score", 0)
        if v12_score < 5:
            recommendations.append("Cần ôn tập lại kiến thức cơ bản")
        elif v12_score < 8:
            recommendations.append("Tiếp tục luyện tập để đạt điểm cao hơn")
        else:
            recommendations.append("Xuất sắc, có thể thử thách với bài toán khó hơn")
        
        # Từ Deep Reasoning
        if deep_analysis.get("status") == "SUCCESS":
            logic_chain = deep_analysis.get("analysis_results", {}).get("logic_chain_analysis", {})
            coherence = logic_chain.get("overall_coherence_score", 0)
            
            if coherence < 0.6:
                recommendations.append("Cần cải thiện tính mạch lạc trong lập luận")
            
            hidden_gaps = logic_chain.get("hidden_gaps", [])
            if hidden_gaps:
                recommendations.append(f"Chú ý {len(hidden_gaps)} lỗ hổng logic ẩn")
        
        return recommendations
    
    def _calculate_system_confidence(self, v12_results: Dict, deep_analysis: Dict) -> float:
        """TÍNH ĐỘ TIN CẬY TỔNG HỢP CỦA HỆ THỐNG"""
        
        # Độ tin cậy của V12 (dựa trên điểm số)
        v12_score = v12_results.get("scoring", {}).get("total_score", 0)
        v12_confidence = min(v12_score / 10, 1.0)
        
        # Độ tin cậy của Deep Reasoning
        deep_quality = deep_analysis.get("analysis_quality", "LOW")
        quality_map = {"HIGH": 0.9, "MEDIUM": 0.7, "LOW": 0.5, "ERROR": 0.3}
        deep_confidence = quality_map.get(deep_quality, 0.5)
        
        # Kết hợp (ưu tiên V12 hơn)
        combined_confidence = (v12_confidence * 0.7 + deep_confidence * 0.3)
        
        return round(combined_confidence, 2)
    
    def _calculate_enhancement_level(self, v12_results: Dict, deep_analysis: Dict) -> str:
        """TÍNH MỨC ĐỘ TĂNG CƯỜNG"""
        
        if deep_analysis.get("status") != "SUCCESS":
            return "NONE"
        
        insights_count = len(deep_analysis.get("key_insights", []))
        deep_quality = deep_analysis.get("analysis_quality", "LOW")
        
        if insights_count >= 3 and deep_quality == "HIGH":
            return "HIGH"
        elif insights_count >= 2 and deep_quality in ["MEDIUM", "HIGH"]:
            return "MEDIUM"
        elif insights_count >= 1:
            return "LOW"
        else:
            return "MINIMAL"
    
    # ========== PHƯƠNG THỨC TẠO BÁO CÁO ==========
    
    def _create_executive_summary(self, integrated_results: Dict) -> Dict:
        """TẠO TÓM TẮT ĐIỀU HÀNH"""
        
        v12_score = integrated_results.get("v12_results", {}).get("scoring", {}).get("total_score", 0)
        system_confidence = integrated_results.get("system_confidence", 0)
        enhancement_level = integrated_results.get("integration_summary", {}).get("enhancement_level", "NONE")
        
        return {
            "final_score": round(v12_score, 2),
            "system_confidence": f"{system_confidence:.0%}",
            "enhancement_level": enhancement_level,
            "key_findings": [
                f"Điểm số: {v12_score:.2f}/10.0",
                f"Độ tin cậy hệ thống: {system_confidence:.0%}",
                f"Mức độ tăng cường: {enhancement_level}"
            ],
            "recommended_action": self._get_recommended_action(v12_score, enhancement_level)
        }
    
    def _create_student_performance_section(self, integrated_results: Dict) -> Dict:
        """TẠO PHẦN ĐÁNH GIÁ HỌC SINH"""
        
        v12_results = integrated_results.get("v12_results", {})
        scoring = v12_results.get("scoring", {})
        error_detection = v12_results.get("error_detection", {})
        
        return {
            "score_breakdown": scoring.get("breakdown", {}),
            "errors_detected": len(error_detection.get("errors", [])),
            "error_categories": self._categorize_errors(error_detection.get("errors", [])),
            "strengths": scoring.get("breakdown", {}).get("strengths", []),
            "weaknesses": scoring.get("breakdown", {}).get("weaknesses", [])
        }
    
    def _create_deep_analysis_section(self, integrated_results: Dict) -> Dict:
        """TẠO PHẦN PHÂN TÍCH SÂU"""
        
        deep_analysis = integrated_results.get("deep_reasoning_analysis", {})
        
        return {
            "pattern_recognition": deep_analysis.get("pattern_recognition", {}),
            "scenario_prediction": deep_analysis.get("scenario_prediction", {}),
            "logic_chain_analysis": deep_analysis.get("logic_chain_analysis", {}),
            "key_insights": integrated_results.get("enhanced_insights", [])
        }
    
    def _create_error_analysis_section(self, integrated_results: Dict) -> Dict:
        """TẠO PHẦN PHÂN TÍCH LỖI"""
        
        v12_results = integrated_results.get("v12_results", {})
        error_detection = v12_results.get("error_detection", {})
        deep_analysis = integrated_results.get("deep_reasoning_analysis", {})
        
        return {
            "v12_errors": error_detection.get("errors", []),
            "deep_reasoning_predictions": error_detection.get("deep_reasoning_predictions", []),
            "hidden_logical_gaps": error_detection.get("hidden_logical_gaps", []),
            "most_common_error": self._find_most_common_error(error_detection.get("errors", []))
        }
    
    def _create_learning_recommendations(self, integrated_results: Dict) -> List[Dict]:
        """TẠO ĐỀ XUẤT HỌC TẬP"""
        
        recommendations = []
        
        # Từ điểm số
        v12_score = integrated_results.get("v12_results", {}).get("scoring", {}).get("total_score", 0)
        
        if v12_score < 5:
            recommendations.append({
                "priority": "HIGH",
                "area": "Kiến thức cơ bản",
                "recommendation": "Ôn tập lại lý thuyết cơ bản và làm bài tập cơ bản",
                "resources": ["Sách giáo khoa", "Bài tập cơ bản chương 1-3"]
            })
        elif v12_score < 8:
            recommendations.append({
                "priority": "MEDIUM",
                "area": "Kỹ năng giải toán",
                "recommendation": "Luyện tập thêm các dạng bài nâng cao",
                "resources": ["Bài tập nâng cao", "Đề thi thử"]
            })
        
        # Từ lỗi
        errors = integrated_results.get("v12_results", {}).get("error_detection", {}).get("errors", [])
        conceptual_errors = [e for e in errors if e.get("is_conceptual", False)]
        
        if conceptual_errors:
            recommendations.append({
                "priority": "HIGH",
                "area": "Hiểu biết khái niệm",
                "recommendation": "Tập trung vào hiểu bản chất khái niệm thay vì học thuộc",
                "resources": ["Giải thích khái niệm", "Bài tập hiểu bản chất"]
            })
        
        return recommendations
    
    def _create_teacher_guidance(self, integrated_results: Dict) -> Dict:
        """TẠO HƯỚNG DẪN CHO GIÁO VIÊN"""
        
        return {
            "focus_areas": self._identify_focus_areas(integrated_results),
            "teaching_strategies": self._suggest_teaching_strategies(integrated_results),
            "assessment_adjustments": self._suggest_assessment_adjustments(integrated_results),
            "follow_up_activities": self._suggest_follow_up_activities(integrated_results)
        }
    
    def _create_overall_assessment(self, integrated_results: Dict) -> Dict:
        """TẠO ĐÁNH GIÁ TỔNG THỂ"""
        
        v12_score = integrated_results.get("v12_results", {}).get("scoring", {}).get("total_score", 0)
        system_confidence = integrated_results.get("system_confidence", 0)
        
        # Xác định mức độ
        if v12_score >= 9 and system_confidence >= 0.8:
            level = "XUẤT SẮC"
            color = "green"
        elif v12_score >= 7 and system_confidence >= 0.7:
            level = "TỐT"
            color = "blue"
        elif v12_score >= 5 and system_confidence >= 0.6:
            level = "ĐẠT"
            color = "orange"
        else:
            level = "CẦN CẢI THIỆN"
            color = "red"
        
        return {
            "level": level,
            "color": color,
            "score": round(v12_score, 2),
            "confidence": f"{system_confidence:.0%}",
            "summary": f"Học sinh đạt mức {level} với điểm số {v12_score:.2f}/10.0"
        }
    
    def _create_latex_deep_reasoning_section(self, deep_analysis: Dict) -> str:
        """TẠO PHẦN DEEP REASONING CHO LATEX"""
        
        if deep_analysis.get("status") != "SUCCESS":
            return "% Không có thông tin Deep Reasoning"
        
        results = deep_analysis.get("analysis_results", {})
        
        latex = """
\\section*{Phân tích sâu với Deep Reasoning Engine}

\\subsection*{Nhận diện mẫu toán học}
"""
        
        pattern_recognition = results.get("pattern_recognition", {})
        if pattern_recognition.get("primary_pattern"):
            pattern = pattern_recognition["primary_pattern"]
            latex += f"""
\\begin{{itemize}}
\\item Pattern chính: \\textbf{{{pattern.get('pattern_name', 'Không xác định')}}}
\\item Độ khớp: {pattern.get('match_score', 0):.1%}
\\item Dòng họ: {pattern.get('lineage', 'Không xác định')}
\\end{{itemize}}
"""
        
        scenario_prediction = results.get("scenario_prediction", {})
        if scenario_prediction.get("recommended_primary_scenario"):
            scenario = scenario_prediction["recommended_primary_scenario"]
            latex += f"""
\\subsection*{Kịch bản giải tối ưu}
\\begin{{itemize}}
\\item Tên: \\textbf{{{scenario.get('name', 'Không xác định')}}}
\\item Độ thanh lịch: {scenario.get('elegance', 0):.1%}
\\item Số bước: {len(scenario.get('solution_steps', []))}
\\end{{itemize}}
"""
        
        logic_chain = results.get("logic_chain_analysis", {})
        if logic_chain.get("quality_assessment"):
            quality = logic_chain["quality_assessment"]
            latex += f"""
\\subsection*{Đánh giá chuỗi logic}
\\begin{{itemize}}
\\item Điểm tổng thể: {quality.get('overall_score', 0):.1f}/100
\\item Mức chất lượng: {quality.get('quality_level', 'Không xác định')}
\\item Điểm mạnh: {', '.join(quality.get('strengths', ['Không có']))[:50]}...
\\item Điểm yếu: {', '.join(quality.get('weaknesses', ['Không có']))[:50]}...
\\end{{itemize}}
"""
        
        return latex
    
    # ========== PHƯƠNG THỨC PHỤ TRỢ BÁO CÁO ==========
    
    def _categorize_errors(self, errors: List[ErrorEvidence]) -> Dict[str, int]:
        """PHÂN LOẠI LỖI"""
        
        categories = {}
        for error in errors:
            if hasattr(error, 'error_code'):
                category = error.error_code[0] if error.error_code else "OTHER"
            else:
                category = error.get("error_code", "OTHER")[0] if error.get("error_code") else "OTHER"
            
            categories[category] = categories.get(category, 0) + 1
        
        return categories
    
    def _find_most_common_error(self, errors: List[ErrorEvidence]) -> str:
        """TÌM LỖI PHỔ BIẾN NHẤT"""
        
        if not errors:
            return "Không có lỗi"
        
        error_codes = []
        for error in errors:
            if hasattr(error, 'error_code'):
                error_codes.append(error.error_code)
            else:
                error_codes.append(error.get("error_code", "UNKNOWN"))
        
        from collections import Counter
        counter = Counter(error_codes)
        most_common = counter.most_common(1)
        
        if most_common:
            return most_common[0][0]
        return "UNKNOWN"
    
    def _get_recommended_action(self, score: float, enhancement_level: str) -> str:
        """LẤY HÀNH ĐỘNG ĐỀ XUẤT"""
        
        if score < 5:
            return "Yêu cầu học sinh học lại và làm lại bài"
        elif score < 7:
            if enhancement_level in ["HIGH", "MEDIUM"]:
                return "Giải thích các insight sâu từ Deep Reasoning"
            else:
                return "Chữa bài chi tiết và giao bài tập tương tự"
        elif score < 9:
            return "Khuyến khích thử các cách giải sáng tạo"
        else:
            return "Giao bài tập nâng cao để phát triển tư duy"
    
    def _identify_focus_areas(self, integrated_results: Dict) -> List[str]:
        """XÁC ĐỊNH VÙNG CẦN TẬP TRUNG"""
        
        focus_areas = []
        
        # Từ lỗi
        errors = integrated_results.get("v12_results", {}).get("error_detection", {}).get("errors", [])
        conceptual_count = sum(1 for e in errors if e.get("is_conceptual", False))
        
        if conceptual_count > 0:
            focus_areas.append("Khắc phục lỗi khái niệm")
        
        # Từ deep reasoning
        deep_analysis = integrated_results.get("deep_reasoning_analysis", {})
        logic_chain = deep_analysis.get("logic_chain_analysis", {})
        coherence = logic_chain.get("overall_coherence_score", 0)
        
        if coherence < 0.7:
            focus_areas.append("Cải thiện tính mạch lạc logic")
        
        return focus_areas
    
    def _suggest_teaching_strategies(self, integrated_results: Dict) -> List[str]:
        """ĐỀ XUẤT CHIẾN LƯỢC DẠY HỌC"""
        
        strategies = []
        
        deep_analysis = integrated_results.get("deep_reasoning_analysis", {})
        pattern_recognition = deep_analysis.get("pattern_recognition", {})
        
        if pattern_recognition.get("primary_pattern"):
            pattern_name = pattern_recognition["primary_pattern"].get("pattern_name", "")
            strategies.append(f"Dạy nhận diện pattern: {pattern_name}")
            strategies.append("Sử dụng case study từ kinh nghiệm tích lũy")
        
        return strategies
    
    def _suggest_assessment_adjustments(self, integrated_results: Dict) -> List[str]:
        """ĐỀ XUẤT ĐIỀU CHỈNH ĐÁNH GIÁ"""
        
        adjustments = []
        
        v12_score = integrated_results.get("v12_results", {}).get("scoring", {}).get("total_score", 0)
        
        if v12_score < 5:
            adjustments.append("Tăng cường đánh giá quá trình thay vì chỉ kết quả cuối")
            adjustments.append("Sử dụng rubric chi tiết hơn")
        
        return adjustments
    
    def _suggest_follow_up_activities(self, integrated_results: Dict) -> List[str]:
        """ĐỀ XUẤT HOẠT ĐỘNG TIẾP THEO"""
        
        activities = []
        
        deep_analysis = integrated_results.get("deep_reasoning_analysis", {})
        scenario_prediction = deep_analysis.get("scenario_prediction", {})
        
        if scenario_prediction.get("layer4_extension"):
            activities.append("Giao bài tập mở rộng từ các kịch bản extension")
            activities.append("Yêu cầu học sinh tìm nhiều cách giải khác nhau")
        
        return activities


# ========== TEST INTEGRATION ==========

def test_integration():
    """
    KIỂM TRA TÍCH HỢP DEEP REASONING VỚI V12
    """
    
    print("\n" + "="*70)
    print("🧪 KIỂM TRA TÍCH HỢP DEEP REASONING + V12")
    print("="*70)
    
    # Tạo integration layer
    integration = DeepReasoningIntegration()
    
    # Dữ liệu test
    problem_text = """
    Bài toán: Cho x, y > 0 thỏa mãn x + y = 1.
    Tìm giá trị nhỏ nhất của biểu thức P = 1/x + 1/y.
    """
    
    student_solution = """
    Bước 1: Ta có x + y = 1.
    Bước 2: Áp dụng bất đẳng thức AM-GM:
        P = (x + y)(1/x + 1/y) = 1*(1/x + 1/y) = 1/x + 1/y.
    Bước 3: Theo AM-GM: 1/x + 1/y ≥ 2√(1/(xy)).
    Bước 4: Mà xy ≤ ((x+y)/2)^2 = 1/4 (theo AM-GM).
    Bước 5: Suy ra 1/(xy) ≥ 4, nên 2√(1/(xy)) ≥ 2*2 = 4.
    Bước 6: Vậy P ≥ 4.
    Bước 7: Dấu bằng xảy ra khi x = y = 1/2.
    Kết luận: Min P = 4.
    """
    
    # Test pipeline tích hợp
    try:
        # Tạo file ảnh giả (trong thực tế sẽ là file thật)
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(problem_text)
            problem_path = f.name
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(student_solution)
            solution_path = f.name
        
        print("\n🔍 BẮT ĐẦU TEST PIPELINE TÍCH HỢP...")
        
        # Chạy pipeline tích hợp
        result = integration.enhanced_grading_pipeline(
            problem_image_path=problem_path,
            student_solution_image_path=solution_path
        )
        
        print("\n✅ TEST THÀNH CÔNG!")
        print(f"\n📊 KẾT QUẢ:")
        print(f"- Điểm số: {result.get('executive_summary', {}).get('final_score', 'N/A')}")
        print(f"- Độ tin cậy: {result.get('executive_summary', {}).get('system_confidence', 'N/A')}")
        print(f"- Mức tăng cường: {result.get('executive_summary', {}).get('enhancement_level', 'N/A')}")
        
        # Xóa file tạm
        import os
        os.unlink(problem_path)
        os.unlink(solution_path)
        
        return result
        
    except Exception as e:
        print(f"\n❌ TEST THẤT BẠI: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    """
    CHẠY TEST TÍCH HỢP
    """
    
    # Test integration
    test_result = test_integration()
    
    if test_result:
        print("\n" + "="*70)
        print("🎯 DEEP REASONING INTEGRATION HOẠT ĐỘNG TỐT!")
        print("="*70)
        
        # Xuất thông tin chi tiết
        print("\n📈 THÔNG TIN CHI TIẾT:")
        print(f"1. Executive Summary: {test_result.get('executive_summary', {})}")
        print(f"2. Số insight: {len(test_result.get('enhanced_insights', []))}")
        print(f"3. Số recommendations: {len(test_result.get('learning_recommendations', []))}")
        
        # Kiểm tra LaTeX output
        latex_report = test_result.get('appendix', {}).get('v12_detailed_results', {}).get('latex_report', '')
        if latex_report and len(latex_report) > 100:
            print(f"4. LaTeX report: {len(latex_report)} ký tự (đã tạo thành công)")
        else:
            print("4. LaTeX report: Không tạo được")
    else:
        print("\n❌ Cần kiểm tra lại cấu hình hệ thống")

# ============================================
# MAIN PIPELINE - SUPER BRAIN V12
# ============================================

class SuperBrainV12:
    """
    HỆ ĐIỀU HÀNH CHÍNH - INTEGRATION 6 MODULES
    """
    
    def __init__(self):
        # Load modules
        self.adn_solver = ADN_Solver()
        self.reader = Reader5Passes()
        self.reconstructor = StudentThinkingReconstructor()
        self.error_detector = EnhancedErrorDetector()
        self.scorer = FairScorer()
        self.latex_gen = LaTeXGenerator()
        
    def grade_batch(self, student_submissions: List[Dict]) -> str:
        """
        CHẤM HÀNG LOẠT - PIPELINE ĐẦY ĐỦ
        
        1. Tự giải đề (ADN)
        2. Đọc bài 5 lần
        3. Tái hiện tư duy
        4. Áp mã lỗi + Red-Team
        5. Tính điểm
        6. Xuất LaTeX
        """
        
        all_results = []
        adn_solution = None
        
        for submission in student_submissions:
            # BƯỚC 1: ADN Solver
            if not adn_solution:
                adn_solution = self.adn_solver.solve(submission["problem_text"])
            
            # BƯỚC 2: Đọc 5 lần
            student_analysis = self.reader.read_student_work(
                submission["images"], 
                submission["ocr_text"]
            )
            
            # BƯỚC 3: Tái hiện tư duy
            reconstruction = self.reconstructor.reconstruct(
                student_analysis, 
                adn_solution
            )
            
            # BƯỚC 4: Áp mã lỗi
            errors_result = self.error_detector.detect_errors(
                reconstruction["steps"],
                adn_solution["solution_steps"]
            )
            
            # BƯỚC 5: Tính điểm
            score_result = self.scorer.calculate_score(
                reconstruction["steps"],
                errors_result["errors"],
                errors_result.get("bonuses", [])
            )
            
            # BƯỚC 6: Nhận xét sư phạm (V10 Tâm)
            pedagogical_feedback = self.error_detector.v10_tam.give_feedback(
                errors_result["errors"][0] if errors_result["errors"] else None,
                reconstruction["steps"][0] if reconstruction["steps"] else None
            )
            
            # Tổng hợp
            student_result = {
                "name": submission["name"],
                "student_id": submission.get("id", ""),
                "analysis": student_analysis,
                "reconstruction": reconstruction,
                "errors": errors_result,
                "score": score_result,
                "pedagogical_feedback": pedagogical_feedback
            }
            
            all_results.append(student_result)
        
        # BƯỚC 7: Xuất LaTeX
        class_stats = self._calculate_class_statistics(all_results)
        latex_output = self.latex_gen.generate(
            all_results, 
            adn_solution, 
            class_stats
        )
        
        return latex_output
    
    def _calculate_class_statistics(self, all_results: List[Dict]) -> Dict:
        """Tính thống kê lớp"""
        
        scores = [r["score"]["total_score"] for r in all_results]
        errors_by_code = {}
        
        for result in all_results:
            for error in result["errors"].get("errors", []):
                if not error.get("is_propagated", False):
                    code = error.get("error_code", "")
                    errors_by_code[code] = errors_by_code.get(code, 0) + 1
        
        most_common_error = max(errors_by_code.items(), key=lambda x: x[1], default=("", 0))[0]
        
        return {
            "total_students": len(all_results),
            "average_score": sum(scores) / len(scores) if scores else 0,
            "max_score": max(scores) if scores else 0,
            "min_score": min(scores) if scores else 0,
            "pass_rate": (sum(1 for s in scores if s >= 5.0) / len(scores)) * 100 if scores else 0,
            "most_common_error": most_common_error
        }

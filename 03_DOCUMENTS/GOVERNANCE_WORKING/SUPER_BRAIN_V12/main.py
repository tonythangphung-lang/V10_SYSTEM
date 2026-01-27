# ============================================
# FILE: main.py (FILE RIÊNG - HỆ ĐIỀU HÀNH CHÍNH)
# ============================================

import json
from typing import List, Dict
from pathlib import Path

# Import các modules
from core.adn_solver import ADN_Solver
from core.reader_5_passes import Reader5Passes
from core.reconstructor import StudentThinkingReconstructor
from core.error_detector import EnhancedErrorDetector
from core.fair_scorer import FairScorer
from core.latex_generator import LaTeXGenerator


class SuperBrainV12:
    """
    SUPER BRAIN V12 - HỆ ĐIỀU HÀNH CHẤM BÀI TỰ ĐỘNG
    Tích hợp đầy đủ 6 modules theo quy trình V2.8.1
    """
    
    def __init__(self, config_path: str = "config.json"):
        """
        KHỞI TẠO HỆ THỐNG
        
        Args:
            config_path: Đường dẫn file cấu hình
        """
        # Load cấu hình
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = json.load(f)
        
        # Khởi tạo 6 modules
        print("🚀 Đang khởi động SUPER BRAIN V12...")
        
        # Module 1: Tự giải đề
        self.adn_solver = ADN_Solver(
            adn_paths={
                "algebra": "knowledge/ADN_DAI_SO_LOP_9_THI_VAO_10_V4.json",
                "inequality": "knowledge/ADN_GIAI_BAT_DANG_THUC_PHONG_CACH_THAY_THANG_V2.json",
                "geometry": "knowledge/ADN_GIAI_HINH_HOC_THUAN_THCS_V3.json",
                "general": "knowledge/ADN_GIAI_TOAN_PHONG_CACH_THAY_THANG_V1.json"
            }
        )
        print("  ✅ Module 1: ADN Solver - Ready")
        
        # Module 2: Đọc bài 5 lần
        self.reader = Reader5Passes(
            rubric_path="knowledge/DANH_MUC_LOI_V2.8.1.json"
        )
        print("  ✅ Module 2: Reader 5 Passes - Ready")
        
        # Module 3: Tái hiện tư duy
        self.reconstructor = StudentThinkingReconstructor()
        print("  ✅ Module 3: Student Thinking Reconstructor - Ready")
        
        # Module 4: Phát hiện lỗi
        self.error_detector = EnhancedErrorDetector(
            rubric_path="knowledge/DANH_MUC_LOI_V2.8.1.json"
        )
        print("  ✅ Module 4: Enhanced Error Detector - Ready")
        
        # Module 5: Tính điểm
        self.scorer = FairScorer()
        print("  ✅ Module 5: Fair Scorer - Ready")
        
        # Module 6: Xuất LaTeX
        self.latex_gen = LaTeXGenerator(
            template_path="knowledge/main.tex"
        )
        print("  ✅ Module 6: LaTeX Generator - Ready")
        
        print("🎯 SUPER BRAIN V12 - KHỞI ĐỘNG THÀNH CÔNG 6 MODULES!")
    
    def grade_single_student(self, student_data: Dict) -> Dict:
        """
        CHẤM 1 HỌC SINH - PIPELINE ĐẦY ĐỦ
        
        Args:
            student_data: {
                "name": "Họ tên học sinh",
                "student_id": "Mã học sinh",
                "problem_text": "Đề bài (nếu có)",
                "images": ["path/to/image1.jpg", ...],
                "ocr_text": "Text đã OCR từ bài làm",
                "max_score": 10.0
            }
            
        Returns:
            Dict: Kết quả chấm chi tiết
        """
        
        print(f"\n📝 Đang chấm bài cho: {student_data['name']}")
        
        # BƯỚC 1: Tự giải đề theo ADN (nếu có đề)
        adn_solution = None
        if student_data.get("problem_text"):
            print("  🔍 Bước 1: Tự giải đề theo ADN...")
            adn_solution = self.adn_solver.solve(student_data["problem_text"])
        else:
            print("  ⚠  Không có đề bài - bỏ qua Bước 1")
        
        # BƯỚC 2: Đọc bài 5 lần
        print("  📖 Bước 2: Đọc bài 5 lần theo DANH_MUC_LOI...")
        student_analysis = self.reader.read_student_work(
            student_data["images"], 
            student_data["ocr_text"]
        )
        
        # BƯỚC 3: Tái hiện tư duy học sinh
        print("  🧠 Bước 3: Tái hiện tư duy học sinh...")
        reconstruction = self.reconstructor.reconstruct(
            student_analysis, 
            adn_solution
        )
        
        # BƯỚC 4: Áp mã lỗi + Red-Team
        print("  🔎 Bước 4: Phát hiện lỗi + Red-Team 4V10...")
        errors_result = self.error_detector.detect_errors(
            reconstruction["steps"],
            adn_solution["solution_steps"] if adn_solution else []
        )
        
        # BƯỚC 5: Tính điểm
        print("  📊 Bước 5: Tính điểm công bằng...")
        score_result = self.scorer.calculate_score(
            reconstruction["steps"],
            errors_result["errors"],
            errors_result.get("bonuses", []),
            student_data.get("max_score", 10.0)
        )
        
        # Tổng hợp kết quả
        result = {
            "student_info": {
                "name": student_data["name"],
                "student_id": student_data.get("student_id", ""),
                "timestamp": "2024-01-27 10:30:00"  # TODO: actual timestamp
            },
            "adn_solution": adn_solution,
            "student_analysis": student_analysis,
            "reconstruction": reconstruction,
            "errors_detected": errors_result,
            "scoring": score_result,
            "summary": {
                "total_score": score_result["total_score"],
                "rank": score_result["rank"],
                "total_errors": len(errors_result["errors"]),
                "conceptual_errors": len([e for e in errors_result["errors"] 
                                         if e.get("is_conceptual", False)]),
                "pedagogical_feedback": self._generate_feedback(score_result)
            }
        }
        
        print(f"  ✅ Hoàn thành: {score_result['total_score']}/10 - {score_result['rank']}")
        return result
    
    def grade_batch(self, student_submissions: List[Dict]) -> str:
        """
        CHẤM HÀNG LOẠT NHIỀU HỌC SINH
        
        Args:
            student_submissions: List[Dict] - Danh sách bài làm học sinh
            
        Returns:
            str: Nội dung file LaTeX (.tex)
        """
        
        print("=" * 60)
        print("📚 SUPER BRAIN V12 - CHẤM HÀNG LOẠT")
        print(f"📁 Số lượng học sinh: {len(student_submissions)}")
        print("=" * 60)
        
        all_results = []
        adn_solution = None
        
        # Chấm từng học sinh
        for i, submission in enumerate(student_submissions, 1):
            print(f"\n[{i}/{len(student_submissions)}] Chấm bài: {submission['name']}")
            
            # Lấy ADN solution từ học sinh đầu tiên (nếu có đề)
            if i == 1 and submission.get("problem_text"):
                adn_solution = self.adn_solver.solve(submission["problem_text"])
            
            # Chấm bài
            result = self.grade_single_student({
                **submission,
                "adn_solution": adn_solution
            })
            
            all_results.append(result)
        
        # Tính thống kê lớp
        class_stats = self._calculate_class_statistics(all_results)
        
        # BƯỚC 6: Xuất LaTeX
        print("\n📄 Bước 6: Xuất file LaTeX...")
        latex_content = self.latex_gen.generate(
            all_results, 
            adn_solution, 
            class_stats
        )
        
        # Lưu file
        output_path = "output/grading_report.tex"
        Path("output").mkdir(exist_ok=True)
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(latex_content)
        
        print(f"✅ Đã xuất file: {output_path}")
        print(f"📊 Thống kê lớp: ĐTB = {class_stats['average_score']:.2f}, Tỉ lệ đạt = {class_stats['pass_rate']:.1f}%")
        
        return latex_content
    
    def _calculate_class_statistics(self, all_results: List[Dict]) -> Dict:
        """Tính thống kê lớp học"""
        
        scores = [r["scoring"]["total_score"] for r in all_results]
        
        # Đếm lỗi theo mã
        error_counts = {}
        for result in all_results:
            for error in result["errors_detected"].get("errors", []):
                code = error.get("error_code", "UNKNOWN")
                error_counts[code] = error_counts.get(code, 0) + 1
        
        most_common_error = max(error_counts.items(), key=lambda x: x[1], default=("", 0))
        
        return {
            "total_students": len(all_results),
            "average_score": sum(scores) / len(scores) if scores else 0,
            "max_score": max(scores) if scores else 0,
            "min_score": min(scores) if scores else 0,
            "pass_rate": (sum(1 for s in scores if s >= 5.0) / len(scores)) * 100 if scores else 0,
            "most_common_error": most_common_error[0],
            "most_common_error_count": most_common_error[1],
            "ranking_distribution": {
                "XUẤT SẮC": sum(1 for r in all_results if r["scoring"]["rank"] == "XUẤT SẮC"),
                "TỐT": sum(1 for r in all_results if r["scoring"]["rank"] == "TỐT"),
                "ĐẠT": sum(1 for r in all_results if r["scoring"]["rank"] == "ĐẠT"),
                "TẠM ỔN": sum(1 for r in all_results if r["scoring"]["rank"] == "TẠM ỔN"),
                "CHƯA ĐẠT": sum(1 for r in all_results if r["scoring"]["rank"] == "CHƯA ĐẠT")
            }
        }
    
    def _generate_feedback(self, score_result: Dict) -> str:
        """Tạo nhận xét sư phạm tự động"""
        
        score = score_result["total_score"]
        rank = score_result["rank"]
        
        feedbacks = {
            "XUẤT SẮC": "Bài làm xuất sắc! Em đã nắm vững kiến thức và trình bày rất tốt. Tiếp tục phát huy!",
            "TỐT": "Bài làm tốt! Em hiểu bài và giải quyết vấn đề hiệu quả. Cần chú ý thêm một số chi tiết nhỏ.",
            "ĐẠT": "Bài đạt yêu cầu! Em đã nắm được kiến thức cơ bản. Cần luyện tập thêm để nâng cao kỹ năng.",
            "TẠM ỔN": "Bài làm tạm ổn! Em cần ôn tập lại kiến thức và chú ý trình bày cẩn thận hơn.",
            "CHƯA ĐẠT": "Em cần ôn tập lại toàn bộ kiến thức. Hãy làm lại bài tập và hỏi thầy cô khi chưa hiểu."
        }
        
        return feedbacks.get(rank, "Cần cố gắng thêm!")


def main():
    """
    HÀM MAIN - CHẠY TỪ COMMAND LINE
    
    Usage: python main.py [--input input.json] [--output output.tex]
    """
    
    import argparse
    
    parser = argparse.ArgumentParser(description="SUPER BRAIN V12 - Chấm bài tự động")
    parser.add_argument("--input", default="input/student_submissions.json",
                       help="File input JSON chứa bài làm học sinh")
    parser.add_argument("--output", default="output/grading_report.tex",
                       help="File output LaTeX")
    parser.add_argument("--config", default="config.json",
                       help="File cấu hình hệ thống")
    
    args = parser.parse_args()
    
    try:
        # Khởi tạo hệ thống
        print("🚀 SUPER BRAIN V12 - KHỞI ĐỘNG...")
        system = SuperBrainV12(config_path=args.config)
        
        # Load dữ liệu đầu vào
        with open(args.input, "r", encoding="utf-8") as f:
            student_submissions = json.load(f)
        
        # Chấm bài
        latex_content = system.grade_batch(student_submissions)
        
        # Lưu file
        Path("output").mkdir(exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(latex_content)
        
        print(f"\n🎉 HOÀN THÀNH! File đã lưu: {args.output}")
        print("👉 Biên dịch LaTeX: pdflatex output/grading_report.tex")
        
    except Exception as e:
        print(f"❌ LỖI: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

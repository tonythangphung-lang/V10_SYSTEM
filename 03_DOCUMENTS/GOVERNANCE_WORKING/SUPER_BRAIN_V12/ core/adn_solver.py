"""
MODULE 1: ADN_SOLVER - TỰ GIẢI ĐỀ THEO ADN THẦY THẮNG
Nhiệm vụ: Giải đề bài theo phong cách ADN để tạo lời giải mẫu chuẩn
"""

import json
import re
from typing import Dict, List, Any
from dataclasses import dataclass, field


@dataclass
class ADNSolution:
    """Lời giải mẫu theo ADN"""
    problem_type: str
    adn_name: str
    steps: List[Dict]  # [{"step": 1, "content": "...", "score": 1.0}]
    answer: str
    total_steps: int
    reasoning: str  # Giải thích tại sao chọn hướng này


class ADN_Solver:
    """
    TỰ GIẢI ĐỀ BÀI THEO ADN THẦY THẮNG
    
    4 ADN CỐT LÕI:
    1. ADN_DAI_SO (Hệ PT, phương trình lớp 9)
    2. ADN_BAT_DANG_THUC (BĐT phong cách Thầy)
    3. ADN_HINH_HOC (Thuần THCS, không tọa độ)
    4. ADN_TONG_HOP (Mặc định cho các dạng khác)
    """
    
    def __init__(self, knowledge_path: str = "./knowledge/"):
        """Khởi tạo và load 4 ADN"""
        self.knowledge_path = knowledge_path
        self.adns = self._load_all_adns()
        
    def _load_all_adns(self) -> Dict:
        """Load 4 file ADN từ folder knowledge"""
        adn_files = {
            "DAI_SO": "ADN_DAI_SO_LOP_9_THI_VAO_10_V4.json",
            "BAT_DANG_THUC": "ADN_GIAI_BAT_DANG_THUC_V2.json",
            "HINH_HOC": "ADN_GIAI_HINH_HOC_THUAN_THCS_V3.json",
            "TONG_HOP": "ADN_GIAI_TOAN_PHONG_CACH_THAY_THANG_V1.json"
        }
        
        adns = {}
        for name, filename in adn_files.items():
            try:
                with open(f"{self.knowledge_path}{filename}", "r", encoding="utf-8") as f:
                    adns[name] = json.load(f)
            except FileNotFoundError:
                # Fallback: Tạo ADN cơ bản từ file .txt/.md đã có
                adns[name] = self._create_fallback_adn(name)
        
        return adns
    
    def _create_fallback_adn(self, adn_name: str) -> Dict:
        """Tạo ADN cơ bản nếu chưa có file JSON"""
        # Đọc từ file .txt/.md gốc
        if adn_name == "DAI_SO":
            return {
                "name": "ADN Đại Số Lớp 9 - Thi Vào 10",
                "philosophy": "Ưu tiên đúng – gọn – trúng dạng đề thi",
                "steps": [
                    "Bước 1: Điều kiện xác định (ghi rõ, gọn)",
                    "Bước 2: Chọn hướng chính (căn→bình phương, đối xứng→S,P)",
                    "Bước 3: Biến đổi tiết chế (mỗi phép có mục tiêu)",
                    "Bước 4: Kiểm nghiệm (loại ngoại lai)",
                    "Bước 5: Kết luận (chốt nghiệm + TMĐK)"
                ],
                "patterns": {
                    "he_phuong_trinh": ["hệ phương trình", "hai ẩn", "giải hệ"],
                    "phuong_trinh_bac_2": ["phương trình bậc hai", "delta", "vi-et"],
                    "gtln_gtnn": ["giá trị lớn nhất", "giá trị nhỏ nhất", "cực trị"]
                }
            }
        elif adn_name == "BAT_DANG_THUC":
            return {
                "name": "ADN Giải Bất Đẳng Thức - Phong Cách Thầy Thắng",
                "philosophy": "Điểm rơi là la bàn, không đoán mò",
                "steps": [
                    "Bước 0: Xác định miền xác định",
                    "Bước 1: Xác định điểm rơi (nội điểm/biên)",
                    "Bước 2: Gắn nhãn mô hình (tổng bình phương/đồng bậc/phân thức)",
                    "Bước 3: Chọn đúng công cụ (AM-GM/Cauchy-Schwarz)",
                    "Bước 4: Biến đổi tối thiểu (mỗi dòng 1 mục tiêu)",
                    "Bước 5: Kết luận dấu bằng"
                ]
            }
        elif adn_name == "HINH_HOC":
            return {
                "name": "ADN Giải Hình Học Thuần THCS",
                "philosophy": "Vẽ hình trước – lập luận sau",
                "steps": [
                    "Bước 1: Vẽ hình & gọi tên chuẩn",
                    "Bước 2: Xác định mô hình (tam giác/song song/trung điểm)",
                    "Bước 3: Chọn công cụ đúng lớp (lớp 8: bằng nhau, lớp 9: đồng dạng)",
                    "Bước 4: Lập luận mạch lạc (Vì… Nên… Suy ra…)",
                    "Bước 5: Kết luận rõ ràng"
                ],
                "grade_tools": {
                    "6-7": ["Tổng góc tam giác", "Góc ngoài", "Tỷ số bằng nhau"],
                    "8": ["Tam giác bằng nhau (CCC,CGC,GCG)", "Trung điểm", "Hình bình hành"],
                    "9": ["Hệ thức lượng tam giác vuông", "Đồng dạng"]
                }
            }
        else:  # TONG_HOP
            return {
                "name": "ADN Giải Toán Tổng Hợp - Phong Cách Thầy Thắng",
                "philosophy": "Nhận dạng mô hình trước khi giải",
                "steps": [
                    "Bước 1: Nhận dạng bài toán (đại số/hình/BĐT, lớp mấy)",
                    "Bước 2: Chọn 1 hướng chính (không rẽ ngang)",
                    "Bước 3: Biến đổi có kiểm soát (mỗi dòng 1 việc)",
                    "Bước 4: Kết luận gọn (chốt + kiểm tra ĐK)"
                ]
            }
    
    def solve(self, problem_text: str) -> ADNSolution:
        """
        GIẢI ĐỀ BÀI THEO ADN
        
        Quy trình:
        1. Phân loại bài toán
        2. Chọn ADN phù hợp
        3. Áp dụng quy trình ADN
        4. Tạo lời giải 10 bước chuẩn
        """
        
        # Bước 1: Phân loại
        problem_type = self._classify_problem(problem_text)
        
        # Bước 2: Chọn ADN
        adn = self._select_adn(problem_type)
        
        # Bước 3: Giải theo ADN
        steps = self._solve_by_adn(problem_text, adn, problem_type)
        
        # Bước 4: Tạo ADNSolution
        return ADNSolution(
            problem_type=problem_type,
            adn_name=adn["name"],
            steps=steps,
            answer=steps[-1]["content"] if steps else "",
            total_steps=len(steps),
            reasoning=self._explain_reasoning(problem_type, adn)
        )
    
    def _classify_problem(self, text: str) -> str:
        """
        PHÂN LOẠI BÀI TOÁN
        
        Output: "DAI_SO_HE_PT" | "DAI_SO_BAC_2" | "HINH_HOC_TAM_GIAC" | 
                "BAT_DANG_THUC" | "TONG_HOP"
        """
        text_lower = text.lower()
        
        # Hình học
        hinh_keywords = ["tam giác", "hình vuông", "đường tròn", "góc", "vuông góc", 
                         "song song", "chứng minh", "tia", "điểm"]
        if sum(k in text_lower for k in hinh_keywords) >= 3:
            return "HINH_HOC_TAM_GIAC"
        
        # Bất đẳng thức
        bdt_keywords = ["chứng minh", "≥", "≤", "lớn nhất", "nhỏ nhất", "bất đẳng thức"]
        if any(k in text_lower for k in bdt_keywords):
            # Phân biệt BĐT vs GTLN/GTNN
            if "giá trị" in text_lower:
                return "DAI_SO_GTLN"
            return "BAT_DANG_THUC"
        
        # Hệ phương trình
        he_keywords = ["hệ phương trình", "hai ẩn", "gọi", "quãng đường", "vận tốc", "thời gian"]
        if any(k in text_lower for k in he_keywords):
            return "DAI_SO_HE_PT"
        
        # Phương trình bậc 2
        bac2_keywords = ["phương trình", "delta", "nghiệm", "vi-et", "x²", "x^2"]
        if any(k in text_lower for k in bac2_keywords):
            return "DAI_SO_BAC_2"
        
        return "TONG_HOP"
    
    def _select_adn(self, problem_type: str) -> Dict:
        """Chọn ADN phù hợp với loại bài"""
        if "HINH_HOC" in problem_type:
            return self.adns["HINH_HOC"]
        elif "BAT_DANG_THUC" in problem_type or "GTLN" in problem_type:
            return self.adns["BAT_DANG_THUC"]
        elif "DAI_SO" in problem_type:
            return self.adns["DAI_SO"]
        else:
            return self.adns["TONG_HOP"]
    
    def _solve_by_adn(self, problem: str, adn: Dict, problem_type: str) -> List[Dict]:
        """
        GIẢI THEO QUY TRÌNH ADN
        
        Mỗi ADN có quy trình riêng, nhưng đều tuân thủ:
        - 10 bước chuẩn
        - Ngắn - gọn - trúng dạng thi
        - Ngôn ngữ sư phạm (Ta có... Suy ra... Do đó...)
        """
        
        steps = []
        
        if problem_type == "DAI_SO_HE_PT":
            # Giải hệ PT theo ADN_DAI_SO
            steps = self._solve_he_phuong_trinh(problem)
        elif problem_type == "HINH_HOC_TAM_GIAC":
            # Giải hình học theo ADN_HINH_HOC
            steps = self._solve_hinh_hoc(problem)
        elif problem_type == "BAT_DANG_THUC":
            # Giải BĐT theo ADN_BAT_DANG_THUC
            steps = self._solve_bat_dang_thuc(problem)
        else:
            # Giải tổng hợp
            steps = self._solve_tong_hop(problem, adn)
        
        return steps
    
    def _solve_he_phuong_trinh(self, problem: str) -> List[Dict]:
        """
        GIẢI HỆ PHƯƠNG TRÌNH THEO ADN_DAI_SO
        
        VD: Ô tô đi từ A đến B, giảm vận tốc 10km/h thì tăng thời gian 1.5h...
        """
        
        # Demo với bài mẫu
        return [
            {
                "step": 1,
                "title": "Gọi ẩn + Điều kiện",
                "content": "Gọi vận tốc dự định là x (km/h, x > 10).",
                "score": 1.0,
                "reasoning": "Điều kiện x > 10 vì phải giảm được 10km/h"
            },
            {
                "step": 2,
                "title": "Gọi ẩn thứ 2 + Điều kiện",
                "content": "Gọi thời gian dự định là y (giờ, y > 1).",
                "score": 1.0,
                "reasoning": "Điều kiện y > 1 vì thời gian phải dương và tăng 1.5h"
            },
            {
                "step": 3,
                "title": "Thiết lập mối quan hệ",
                "content": "Quãng đường AB dài xy (km).",
                "score": 1.0,
                "reasoning": "Công thức s = v·t"
            },
            {
                "step": 4,
                "title": "Lập PT (1)",
                "content": "Nếu vận tốc giảm 10 km/h, thời gian là y+1.5 (giờ). Ta có PT: (x-10)(y+1.5) = xy.",
                "score": 1.0,
                "reasoning": "Quãng đường không đổi"
            },
            {
                "step": 5,
                "title": "Lập PT (2)",
                "content": "Nếu vận tốc tăng 10 km/h, thời gian là y-1 (giờ). Ta có PT: (x+10)(y-1) = xy.",
                "score": 1.0,
                "reasoning": "Quãng đường không đổi"
            },
            {
                "step": 6,
                "title": "Biến đổi PT (1)",
                "content": "Khai triển: xy + 1.5x - 10y - 15 = xy ⇔ 1.5x - 10y = 15.",
                "score": 1.0,
                "reasoning": "Rút gọn xy hai vế"
            },
            {
                "step": 7,
                "title": "Biến đổi PT (2)",
                "content": "Khai triển: xy - x + 10y - 10 = xy ⇔ -x + 10y = 10.",
                "score": 1.0,
                "reasoning": "Rút gọn xy hai vế"
            },
            {
                "step": 8,
                "title": "Giải hệ - Tìm x",
                "content": "Cộng hai PT: 1.5x - 10y + (-x + 10y) = 15 + 10 ⇔ 0.5x = 25 ⇒ x = 50 (TMĐK).",
                "score": 1.0,
                "reasoning": "Phép cộng đại số để khử y"
            },
            {
                "step": 9,
                "title": "Giải hệ - Tìm y",
                "content": "Thay x = 50 vào PT (2): -50 + 10y = 10 ⇒ y = 6 (TMĐK).",
                "score": 1.0,
                "reasoning": "Thế ngược để tìm ẩn còn lại"
            },
            {
                "step": 10,
                "title": "Kết luận",
                "content": "Quãng đường AB = 50 × 6 = 300 km.",
                "score": 1.0,
                "reasoning": "Trả lời đúng câu hỏi đề bài"
            }
        ]
    
    def _solve_hinh_hoc(self, problem: str) -> List[Dict]:
        """GIẢI HÌNH HỌC THEO ADN_HINH_HOC"""
        # Demo - Thực tế cần NLP để parse đề
        return [
            {"step": 1, "title": "Vẽ hình", "content": "Vẽ tam giác ABC vuông tại A.", "score": 1.5},
            {"step": 2, "title": "Ghi giả thiết", "content": "Cho AB = 3cm, AC = 4cm.", "score": 0.5},
            # ... 8 bước nữa
            {"step": 10, "title": "Kết luận", "content": "Vậy BC = 5cm.", "score": 1.0}
        ]
    
    def _solve_bat_dang_thuc(self, problem: str) -> List[Dict]:
        """GIẢI BẤT ĐẲNG THỨC THEO ADN_BAT_DANG_THUC"""
        return [
            {"step": 0, "title": "Điều kiện", "content": "Với a, b, c > 0.", "score": 0.5},
            {"step": 1, "title": "Điểm rơi", "content": "Dấu bằng xảy ra khi a = b = c.", "score": 0.5},
            # ... 8 bước nữa
            {"step": 10, "title": "Kết luận", "content": "Vậy BĐT được chứng minh, dấu bằng khi a=b=c.", "score": 1.0}
        ]
    
    def _solve_tong_hop(self, problem: str, adn: Dict) -> List[Dict]:
        """GIẢI TỔNG HỢP - Fallback"""
        return [
            {"step": 1, "title": "Phân tích đề", "content": "Nhận dạng: " + problem[:50] + "...", "score": 1.0},
            {"step": 2, "title": "Bước giải", "content": "Áp dụng công thức/định lý phù hợp.", "score": 9.0}
        ]
    
    def _explain_reasoning(self, problem_type: str, adn: Dict) -> str:
        """Giải thích tại sao chọn hướng giải này"""
        return f"Bài toán thuộc dạng {problem_type}, áp dụng {adn['name']} với triết lý: {adn.get('philosophy', 'N/A')}"


# ============================================================================
# DEMO USAGE
# ============================================================================
if __name__ == "__main__":
    solver = ADN_Solver()
    
    problem = """
    Một ô tô dự định đi từ A đến B. Nếu giảm vận tốc đi 10 km/h thì thời gian tăng 1,5 giờ.
    Nếu tăng vận tốc thêm 10 km/h thì thời gian giảm 1 giờ. Tính quãng đường AB.
    """
    
    solution = solver.solve(problem)
    
    print("=" * 70)
    print(f"LOẠI BÀI: {solution.problem_type}")
    print(f"ADN SỬ DỤNG: {solution.adn_name}")
    print(f"TỔNG SỐ BƯỚC: {solution.total_steps}")
    print("=" * 70)
    
    for step in solution.steps:
        print(f"\nBước {step['step']}: {step['title']}")
        print(f"  → {step['content']}")
        print(f"  → Điểm: {step['score']}")
    
    print("\n" + "=" * 70)
    print(f"ĐÁP ÁN: {solution.answer}")
    print(f"GIẢI THÍCH: {solution.reasoning}")

class UniversalContextEngine:
    """
    Bộ não tổng hợp phân tích mọi loại bài toán
    """
    
    def __init__(self):
        # Các engine chuyên biệt
        self.geometry_engine = MathContextEngine()  # Giả sử đã có từ trước
        self.algebra_engine = AlgebraicContextEngine()
        self.combinatorics_engine = CombinatoricsContextEngine()
        
        # Bộ phân loại tổng quát
        self.classifier = self._build_problem_classifier()
    
    def _build_problem_classifier(self) -> Dict:
        """Xây dựng bộ phân loại bài toán"""
        return {
            "geometry_keywords": [
                "tam giác", "đường tròn", "góc", "vuông góc", "song song",
                "diện tích", "chu vi", "hình", "đường cao", "trung tuyến"
            ],
            "algebra_keywords": [
                "phương trình", "bất phương trình", "hàm số", "đa thức",
                "giải", "tìm x", "biến", "hệ số", "nghiệm", "đồ thị"
            ],
            "combinatorics_keywords": [
                "tổ hợp", "chỉnh hợp", "hoán vị", "xác suất", "cách chọn",
                "bao nhiêu cách", "đếm", "nhị thức", "nguyên lý"
            ],
            "calculus_keywords": [
                "đạo hàm", "tích phân", "giới hạn", "liên tục", "khả vi",
                "nguyên hàm", "diện tích hình phẳng", "thể tích"
            ]
        }
    
    def analyze_problem(self, text: str) -> Dict:
        """
        Phân tích bài toán tổng quát, tự động nhận diện loại
        """
        # Bước 1: Phân loại bài toán
        problem_category = self._categorize_problem(text)
        
        # Bước 2: Phân tích bằng engine chuyên biệt
        analysis_result = self._analyze_with_specialized_engine(text, problem_category)
        
        # Bước 3: Tổng hợp thông tin
        summary = self._summarize_analysis(analysis_result, problem_category)
        
        # Bước 4: Đề xuất giải pháp
        solution_approach = self._suggest_solution_approach(analysis_result, problem_category)
        
        return {
            "problem_category": problem_category,
            "specialized_analysis": analysis_result,
            "summary": summary,
            "solution_approach": solution_approach,
            "confidence": self._calculate_analysis_confidence(analysis_result),
            "cross_references": self._find_cross_references(text, problem_category)
        }
    
    def _categorize_problem(self, text: str) -> str:
        """Phân loại bài toán thành hình học, đại số, tổ hợp, v.v."""
        text_lower = text.lower()
        
        # Đếm từ khóa của từng loại
        scores = {
            "geometry": 0,
            "algebra": 0,
            "combinatorics": 0,
            "calculus": 0
        }
        
        for category, keywords in self.classifier.items():
            cat_name = category.replace("_keywords", "")
            for keyword in keywords:
                if keyword in text_lower:
                    scores[cat_name] += 1
        
        # Loại có điểm cao nhất
        main_category = max(scores.items(), key=lambda x: x[1])[0]
        
        # Nếu điểm quá thấp, phân loại là "general"
        if scores[main_category] < 2:
            return "general"
        
        return main_category
    
    def _analyze_with_specialized_engine(self, text: str, category: str) -> Dict:
        """Phân tích bằng engine chuyên biệt"""
        if category == "geometry":
            return self.geometry_engine.analyze_problem_structure(text)
        elif category == "algebra":
            return self.algebra_engine.analyze_algebraic_structure(text)
        elif category == "combinatorics":
            return self.combinatorics_engine.analyze_combinatorics_structure(text)
        elif category == "calculus":
            # Có thể thêm Calculus engine sau
            return {"category": "calculus", "message": "Chưa hỗ trợ phân tích chi tiết"}
        else:
            return self._analyze_general_problem(text)
    
    def _analyze_general_problem(self, text: str) -> Dict:
        """Phân tích bài toán chung (khi không xác định được loại)"""
        # Trích xuất các thành phần cơ bản
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        
        # Tìm các câu hỏi
        questions = [s for s in sentences if any(q in s.lower() for q in 
                    ["tính", "tìm", "chứng minh", "giải", "cho biết"])]
        
        # Tìm các dữ kiện
        facts = [s for s in sentences if s not in questions]
        
        # Tìm số và biến
        numbers = re.findall(r'\b\d+(?:\.\d+)?\b', text)
        variables = re.findall(r'\b([a-zA-Z])\b', text)
        
        return {
            "sentences": len(sentences),
            "questions": questions,
            "facts": facts,
            "numbers_found": numbers,
            "variables_found": variables,
            "structure": "general" if len(questions) == 1 else "multi_part"
        }
    
    def _summarize_analysis(self, analysis: Dict, category: str) -> Dict:
        """Tổng hợp kết quả phân tích"""
        if category == "geometry":
            entities = analysis.get("entities", [])
            return {
                "type": "geometry",
                "entities_count": len(entities),
                "problem_type": analysis.get("problem_type", "unknown"),
                "main_entities": [e.name for e in entities[:3]]
            }
        
        elif category == "algebra":
            components = analysis.get("components", {})
            return {
                "type": "algebra",
                "equations": len(components.get("equations", [])),
                "variables": len(components.get("variables", set())),
                "problem_type": analysis.get("problem_type", "unknown")
            }
        
        elif category == "combinatorics":
            return {
                "type": "combinatorics",
                "problem_type": analysis.get("problem_type", "unknown"),
                "parameters": analysis.get("parameters", {}).get("numbers", []),
                "constraints": len(analysis.get("constraints", []))
            }
        
        return {
            "type": category,
            "details": "general_analysis"
        }
    
    def _suggest_solution_approach(self, analysis: Dict, category: str) -> List[str]:
        """Đề xuất hướng giải dựa trên phân tích"""
        approaches = []
        
        if category == "geometry":
            problem_type = analysis.get("problem_type", "")
            if "triangle" in problem_type:
                approaches.append("Vẽ hình và đánh dấu các dữ kiện")
                approaches.append("Sử dụng định lý Pythagoras nếu có góc vuông")
                approaches.append("Áp dụng tính chất đường phân giác/trung tuyến")
        
        elif category == "algebra":
            problem_type = analysis.get("problem_type", "")
            if "system" in problem_type:
                approaches.append("Sử dụng phương pháp thế hoặc cộng đại số")
            elif "quadratic" in problem_type:
                approaches.append("Tính delta và xét dấu")
        
        elif category == "combinatorics":
            problem_type = analysis.get("problem_type", "")
            if "counting" in problem_type:
                approaches.append("Xác định quy tắc đếm (cộng/nhân)")
                approaches.append("Sử dụng công thức tổ hợp/chỉnh hợp phù hợp")
        
        # Cách tiếp cận chung
        approaches.append("Đọc kỹ đề bài và xác định yêu cầu chính")
        approaches.append("Liệt kê tất cả dữ kiện đã cho")
        approaches.append("Kiểm tra lại kết quả với điều kiện ban đầu")
        
        return approaches
    
    def _calculate_analysis_confidence(self, analysis: Dict) -> float:
        """Tính độ tin cậy của phân tích"""
        confidence = 0.5  # Mặc định
        
        # Dựa trên độ chi tiết của phân tích
        if "entities" in analysis and len(analysis["entities"]) > 0:
            confidence += 0.2
        
        if "components" in analysis and analysis["components"]:
            confidence += 0.1
        
        if "problem_type" in analysis and analysis["problem_type"] != "unknown":
            confidence += 0.2
        
        return min(confidence, 1.0)
    
    def _find_cross_references(self, text: str, category: str) -> List[str]:
        """Tìm các tham chiếu chéo giữa các phần"""
        references = []
        
        # Tìm các phần được đánh số
        numbered_parts = re.findall(r'([a-zA-Z]?)\s*[\)\]]\s*([^\)\]]+)', text)
        
        for marker, content in numbered_parts:
            if marker:
                references.append(f"Phần {marker}: {content[:50]}...")
        
        # Tìm các liên kết logic
        logic_connectors = ["suy ra", "do đó", "vì", "nên", "từ"]
        for connector in logic_connectors:
            if connector in text.lower():
                references.append(f"Sử dụng logic '{connector}'")
        
        return references

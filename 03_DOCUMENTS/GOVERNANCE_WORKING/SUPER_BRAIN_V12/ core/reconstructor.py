class StudentThinkingReconstructor:
    """
    NHIỆM VỤ: Tái hiện tư duy học sinh + So sánh với ADN
    INPUT: Kết quả 5 lần đọc + Lời giải mẫu ADN
    OUTPUT: Sơ đồ tư duy + Chia 10-20 bước
    """
    
    def reconstruct(self, student_analysis: Dict, adn_solution: Dict) -> Dict:
        """
        BƯỚC 1: VẼ SƠ ĐỒ TƯ DUY HỌC SINH
        ├─ Input: Phân tích từ 5 lần đọc
        ├─ Output: Mind-map ngắn gọn
        └─ Tool: Reverse Reasoning (từ V10_ALL_IN_ONE)
        
        BƯỚC 2: CHIA NHỎ THÀNH 10-20 BƯỚC
        ├─ TH1: Hình học 1 câu → 20 bước
        ├─ TH2: Đại số (PT, hệ) → 10 bước
        ├─ TH3: Câu 1.5-5đ → chia theo 0.5đ
        ├─ TH4: Câu 1.0-1.5đ → chia theo 0.25đ
        ├─ TH5: Câu 0.5-1.0đ → chia theo 0.125đ
        └─ TH6: Bài nghi ngờ → 50 bước
        
        Nguyên tắc chia:
        ├─ Hình vẽ: 15% tổng điểm
        ├─ Nội dung: phân theo nhóm
        │   ├─ Nhóm điều kiện
        │   ├─ Nhóm đơn vị
        │   ├─ Nhóm kết luận
        │   ├─ Nhóm lập luận
        │   ├─ Nhóm công thức
        │   └─ Nhóm ý tưởng sáng tạo
        └─ Điểm các ý chia đều (nếu đề không quy định)
        
        BƯỚC 3: SO SÁNH VỚI ADN
        ├─ Học sinh đi đúng hướng ADN không?
        ├─ Bước nào khác? Tại sao khác?
        ├─ Có cách ngắn hơn không?
        └─ Điểm mạnh/yếu của bài học sinh
        """
        
        # Tạo mind-map
        student_mindmap = self.reverse_reasoner.build_mindmap(student_analysis)
        
        # Chia bước
        steps = self._divide_into_steps(student_analysis, adn_solution)
        
        # So sánh
        comparison = self._compare_with_adn(steps, adn_solution)
        
        return {
            "student_mindmap": student_mindmap,
            "steps": steps,  # List[Dict]: step_num, title, standard_score, content
            "comparison": comparison,
            "strengths": comparison["strengths"],
            "weaknesses": comparison["weaknesses"]
        }reconstructor.py        # Module 3: Tái hiện tư duy

class ErrorDetector:
    """
    NHIỆM VỤ: Áp mã lỗi 60 mã + Red-Team kiểm tra chéo
    INPUT: Phân tích 20 bước
    OUTPUT: Danh sách lỗi + Chain of Evidence
    """
    
    def __init__(self):
        # Load 60 mã lỗi từ DANH_MUC_LOI_V2.8.1
        self.rubric_60 = self._load_rubric()
        
        # Khởi tạo 4V10
        self.v10_chinh = V10_Chinh()  # Quyết định chính
        self.v10_minh = V10_Minh()    # Audit lỗi
        self.v10_tue = V10_Tue()      # Đối soát barem
        self.v10_tam = V10_Tam()      # Nhận xét sư phạm
        
    def detect_errors(self, student_steps: List[Dict], adn_steps: List[Dict]) -> Dict:
        """
        BƯỚC 1: ÁP MÃ LỖI CHUYÊN SÂU (60 MÃ)
        ├─ Nhóm A: Số học & đại số (A01-A10) → trừ 0.25-0.5đ
        ├─ Nhóm B: Phương trình (B11-B20) → trừ 0.25đ
        ├─ Nhóm C: Biểu thức (C21-C30) → trừ 0.25đ
        ├─ Nhóm D: Hình học (D31-D40) → trừ 0.25đ
        ├─ Nhóm E: Thực tế (E41-E50) → trừ 0.25đ
        └─ Nhóm F: Tư duy (F51-F60) → trừ 0.25đ
        
        MÃ THƯỞNG:
        ├─ S01: Ý tưởng sáng tạo → +0.25đ
        ├─ S02: Vẽ đường phụ hợp lý → +0.25đ
        └─ S03: Trình bày sạch đẹp → +0.25đ
        
        NGUYÊN TẮC:
        ├─ Mỗi lỗi PHẢI có bằng chứng (where + quote)
        ├─ Không chắc → gắn ⚠ OCR-UNCERTAIN
        └─ OCR kém KHÔNG có quyền trừ logic
        
        BƯỚC 2: RED-TEAM KIỂM TRA CHÉO
        ├─ V10_Chính: "Tôi quyết định trừ L01 ở bước 5"
        ├─ V10_Minh: "Có bằng chứng không? Xem lại!"
        ├─ V10_Tuệ: "Đối soát barem: trừ 0.25đ/1.0đ = OK"
        └─ V10_Tâm: "Lời khuyên: Em cần lập luận rõ hơn"
        
        BƯỚC 3: CHAIN OF EVIDENCE
        ├─ Evidence_1: "Bước 5: Thiếu lập luận"
        │   ├─ Where: "Dòng 8-9"
        │   ├─ Quote: "... (x-10)(y+1.5) = xy [nhảy sang] 1.5x - 10y = 15"
        │   ├─ Expected: "Phải có dòng khai triển"
        │   ├─ Code: L01
        │   └─ Deduction: -0.25đ
        └─ Evidence_2: ...
        """
        
        # Bước 1: Duyệt từng bước học sinh
        errors = []
        for i, student_step in enumerate(student_steps):
            adn_step = adn_steps[i] if i < len(adn_steps) else None
            
            # So sánh
            step_errors = self._compare_step(student_step, adn_step)
            errors.extend(step_errors)
        
        # Bước 2: Red-Team
        errors = self._redteam_validate(errors)
        
        # Bước 3: Chain of Evidence
        evidence_chain = self._build_evidence_chain(errors)
        
        return {
            "errors": errors,
            "evidence_chain": evidence_chain,
            "v10_logs": self._get_4v10_logs(),
            "total_deduction": sum(e["deduction"] for e in errors)
        }

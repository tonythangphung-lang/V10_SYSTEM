# FILE: core/error_detector.py

import json
from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum

class ErrorCategory(Enum):
    """Nhóm lỗi"""
    NUMBER_ALGEBRA = "A"  # A01-A10
    EQUATION = "B"        # B11-B20
    EXPRESSION = "C"      # C21-C30
    GEOMETRY = "D"        # D31-D40
    REAL_WORLD = "E"      # E41-E50
    THINKING = "F"        # F51-F60

@dataclass
class Error:
    """Một lỗi cụ thể"""
    code: str
    category: ErrorCategory
    step_num: int
    title: str
    where: str  # Vị trí trong bài (dòng X-Y)
    quote: str  # Trích dẫn nội dung lỗi
    expected: str  # Nội dung đúng
    deduction: float  # Số điểm trừ
    evidence_chain: List[str]  # Chuỗi bằng chứng
    is_conceptual: bool = False  # Lỗi khái niệm
    is_propagated: bool = False  # Lỗi lan truyền

@dataclass
class Bonus:
    """Điểm thưởng"""
    code: str
    title: str
    where: str
    quote: str
    bonus: float

class ErrorDetector:
    """
    NHIỆM VỤ: Áp mã lỗi 60 mã + Red-Team kiểm tra chéo
    
    TRIẾT LÝ:
    - Mỗi lỗi PHẢI có bằng chứng (where + quote)
    - Không chắc → gắn ⚠ OCR-UNCERTAIN
    - OCR kém KHÔNG có quyền trừ logic
    - Red-Team 4V10 tranh luận để quyết định
    """
    
    def __init__(self, rubric_path: str = "knowledge/DANH_MUC_LOI_V2.8.1.json"):
        # Load 60 mã lỗi chuẩn
        with open(rubric_path, "r", encoding="utf-8") as f:
            self.rubric_60 = json.load(f)
        
        # Khởi tạo 4V10
        self.v10_chinh = V10_Chinh()  # Quyết định chính
        self.v10_minh = V10_Minh()    # Audit lỗi
        self.v10_tue = V10_Tue()      # Đối soát barem
        self.v10_tam = V10_Tam()      # Nhận xét sư phạm
        
        # Log tranh luận
        self.debate_logs = []
    
    def detect_errors(self, student_steps: List, adn_steps: List) -> Dict:
        """
        PIPELINE PHÁT HIỆN LỖI:
        
        BƯỚC 1: Áp mã lỗi chuyên sâu (60 mã)
        BƯỚC 2: Red-Team kiểm tra chéo
        BƯỚC 3: Chain of Evidence
        BƯỚC 4: Tính tổng điểm trừ
        """
        
        # BƯỚC 1: ÁP MÃ LỖI
        errors = []
        bonuses = []
        
        for i, student_step in enumerate(student_steps):
            adn_step = adn_steps[i] if i < len(adn_steps) else None
            
            # So sánh từng bước
            step_errors, step_bonuses = self._detect_step_errors(
                student_step, adn_step, i+1
            )
            
            errors.extend(step_errors)
            bonuses.extend(step_bonuses)
        
        # BƯỚC 2: RED-TEAM
        errors = self._redteam_validate(errors)
        
        # BƯỚC 3: CHAIN OF EVIDENCE
        evidence_chain = self._build_evidence_chain(errors)
        
        # BƯỚC 4: TÍNH TỔNG
        total_deduction = sum(e.deduction for e in errors if not e.is_propagated)
        total_bonus = sum(b.bonus for b in bonuses)
        
        return {
            "errors": errors,
            "bonuses": bonuses,
            "evidence_chain": evidence_chain,
            "total_deduction": total_deduction,
            "total_bonus": total_bonus,
            "v10_logs": self.debate_logs
        }
    
    def _detect_step_errors(self, student_step, adn_step, step_num: int) -> Tuple[List[Error], List[Bonus]]:
        """
        PHÁT HIỆN LỖI TRONG 1 BƯỚC
        
        Kiểm tra:
        1. Thiếu hình vẽ (P01)
        2. Thiếu điều kiện (55)
        3. Thiếu đơn vị (D39)
        4. Thiếu lập luận (L01)
        5. Sai công thức (C21-C30)
        6. Sai logic (F51-F60)
        7. ...
        """
        
        errors = []
        bonuses = []
        
        # KIỂM TRA P01: Thiếu hình vẽ
        if student_step.has_figure == False and adn_step and adn_step.get("requires_figure", False):
            errors.append(Error(
                code="P01",
                category=ErrorCategory.GEOMETRY,
                step_num=step_num,
                title="Thiếu hình vẽ",
                where=f"Bước {step_num}",
                quote="[Không có hình vẽ]",
                expected="Vẽ hình đúng giả thiết",
                deduction=0.15 * 10,  # 15% tổng điểm
                evidence_chain=["Đề bài yêu cầu hình vẽ", "Học sinh không vẽ"],
                is_conceptual=True
            ))
        
        # KIỂM TRA 55: Thiếu điều kiện
        if student_step.has_condition == False and step_num == 1:
            errors.append(Error(
                code="55",
                category=ErrorCategory.EXPRESSION,
                step_num=step_num,
                title="Thiếu điều kiện xác định",
                where=f"Bước {step_num}",
                quote="[Không nêu điều kiện]",
                expected="Điều kiện: x ≥ 0, x ≠ 1",
                deduction=0.25,
                evidence_chain=["Biểu thức có căn và phân số", "Học sinh không nêu ĐKXĐ"],
                is_conceptual=False
            ))
        
        # KIỂM TRA L01: Thiếu lập luận
        if self._check_missing_reasoning(student_step, adn_step):
            errors.append(Error(
                code="L01",
                category=ErrorCategory.THINKING,
                step_num=step_num,
                title="Thiếu lập luận",
                where=f"Bước {step_num}",
                quote=student_step.content[:100],
                expected="Cần giải thích chi tiết bước biến đổi",
                deduction=0.25,
                evidence_chain=["Nhảy từ A sang B", "Không có lập luận trung gian"],
                is_conceptual=False
            ))
        
        # KIỂM TRA S01: Ý tưởng sáng tạo (THƯỞNG)
        if self._check_creative_idea(student_step, adn_step):
            bonuses.append(Bonus(
                code="S01",
                title="Ý tưởng sáng tạo",
                where=f"Bước {step_num}",
                quote=student_step.content[:100],
                bonus=0.25
            ))
        
        return errors, bonuses
    
    def _check_missing_reasoning(self, student_step, adn_step)
    if not adn_step:
        return False
    
    # So sánh độ dài
    student_len = len(student_step.content)
    adn_len = len(adn_step.get("content", ""))
    
    # Nếu học sinh viết quá ngắn so với ADN → thiếu lập luận
    if student_len < adn_len * 0.5:
        return True
    
    # Kiểm tra từ khóa lập luận
    reasoning_keywords = ["vì", "do", "nên", "suy ra", "ta có", "mà", "nên"]
    has_reasoning = any(kw in student_step.content.lower() for kw in reasoning_keywords)
    
    return not has_reasoning

def _check_creative_idea(self, student_step, adn_step) -> bool:
    """Kiểm tra ý tưởng sáng tạo"""
    
    if not adn_step:
        return False
    
    # So sánh với ADN
    from difflib import SequenceMatcher
    similarity = SequenceMatcher(None, student_step.content, adn_step.get("content", "")).ratio()
    
    # Nếu khác biệt đáng kể và đúng → sáng tạo
    if similarity < 0.3 and student_step.standard_score > 0:
        return True
    
    return False

def _redteam_validate(self, errors: List[Error]) -> List[Error]:
    """
    RED-TEAM KIỂM TRA CHÉO
    
    4V10 tranh luận:
    - V10_Chính: Quyết định trừ điểm
    - V10_Minh: Audit bằng chứng
    - V10_Tuệ: Đối soát barem
    - V10_Tâm: Nhận xét sư phạm
    """
    
    validated_errors = []
    
    for error in errors:
        # V10_Chính đề xuất
        chinh_decision = self.v10_chinh.review_error(error)
        self.debate_logs.append({
            "agent": "V10_Chính",
            "error_code": error.code,
            "decision": chinh_decision["decision"],
            "reason": chinh_decision["reason"]
        })
        
        # V10_Minh audit
        minh_audit = self.v10_minh.audit_evidence(error)
        self.debate_logs.append({
            "agent": "V10_Minh",
            "error_code": error.code,
            "audit": minh_audit["result"],
            "evidence_quality": minh_audit["quality"]
        })
        
        # V10_Tuệ đối soát
        tue_check = self.v10_tue.check_barem(error)
        self.debate_logs.append({
            "agent": "V10_Tuệ",
            "error_code": error.code,
            "barem_ok": tue_check["ok"],
            "adjusted_deduction": tue_check["deduction"]
        })
        
        # V10_Tâm nhận xét
        tam_feedback = self.v10_tam.give_feedback(error)
        self.debate_logs.append({
            "agent": "V10_Tâm",
            "error_code": error.code,
            "feedback": tam_feedback["message"]
        })
        
        # Quyết định cuối cùng
        if chinh_decision["decision"] == "ACCEPT" and minh_audit["result"] == "VALID":
            error.deduction = tue_check["deduction"]
            validated_errors.append(error)
    
    return validated_errors

def _build_evidence_chain(self, errors: List[Error]) -> List[Dict]:
    """
    XÂY DỰNG CHUỖI BẰNG CHỨNG
    
    Mỗi lỗi có:
    1. Where: Vị trí cụ thể
    2. Quote: Trích dẫn
    3. Expected: Nội dung đúng
    4. Chain: Chuỗi lý lẽ
    """
    
    chain = []
    
    for error in errors:
        chain.append({
            "error_code": error.code,
            "step_num": error.step_num,
            "title": error.title,
            "where": error.where,
            "quote": error.quote,
            "expected": error.expected,
            "evidence": error.evidence_chain,
            "deduction": error.deduction,
            "is_conceptual": error.is_conceptual,
            "is_propagated": error.is_propagated
        })
    
    return chain
    MOCK 4V10
class V10_Chinh:
"""V10 Chính - Quyết định chính"""
def review_error(self, error: Error) -> Dict:
return {
"decision": "ACCEPT",
"reason": f"Lỗi {error.code} có bằng chứng rõ ràng"
}
class V10_Minh:
"""V10 Minh - Audit lỗi"""
def audit_evidence(self, error: Error) -> Dict:
return {
"result": "VALID",
"quality": "HIGH"
}
class V10_Tue:
"""V10 Tuệ - Đối soát barem"""
def check_barem(self, error: Error) -> Dict:
return {
"ok": True,
"deduction": error.deduction
}
class V10_Tam:
"""V10 Tâm - Nhận xét sư phạm"""
def give_feedback(self, error: Error) -> Dict:
return {
"message": f"Em nên chú ý: {error.title}"
}

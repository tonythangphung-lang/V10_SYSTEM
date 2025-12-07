# ============================================
# V10_PIPELINE_API_STUB.PY  (Version 1.0)
# Hệ thống API khung cho V10 – Chấm bài zero-cost
# ============================================

from fastapi import FastAPI, UploadFile
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI(
    title="V10 Zero-Cost Grading API (Stub)",
    description="API khung tạo pipeline xử lý ảnh → hiểu bài → chấm → feedback.",
    version="1.0"
)

# ------------------------------------------------------
# 1. MODELS
# ------------------------------------------------------

class SegmentResult(BaseModel):
    lines: List[str]
    meta: Dict[str, Any]

class OCRResult(BaseModel):
    raw_text: List[str]
    confidence: float

class SolveResult(BaseModel):
    answers: List[Any]
    reasoning: List[str]

class CompareResult(BaseModel):
    score: float
    mistakes: List[str]
    correct_rate: float

class FeedbackResult(BaseModel):
    message_for_student: str
    message_for_teacher: str
    suggestions: List[str]


# ------------------------------------------------------
# 2. ENDPOINTS
# ------------------------------------------------------

@app.post("/upload_image")
async def upload_image(file: UploadFile):
    """
    Nhận ảnh gốc từ giáo viên học sinh gửi lên.
    Output: id ảnh hoặc response stub.
    """
    return {
        "status": "received",
        "filename": file.filename,
        "message": "Image uploaded successfully (stub)."
    }


@app.post("/preprocess")
async def preprocess_image():
    """
    Module xử lý ảnh đầu vào (stub):
    - Resize
    - Normalize sáng
    - Crop viền
    - Remove noise
    """
    return {
        "status": "ok",
        "step": "preprocess",
        "message": "Preprocess completed (stub)."
    }


@app.post("/segment", response_model=SegmentResult)
async def segment_stub():
    """
    Tách dòng – bản stub.
    """
    return SegmentResult(
        lines=["x + 1 = 5", "x = 4"],
        meta={"mode": "stub", "quality": "unknown"}
    )


@app.post("/ocr", response_model=OCRResult)
async def ocr_stub():
    """
    OCR sơ bộ (stub)
    """
    return OCRResult(
        raw_text=["x + 1 = 5", "x = 4"],
        confidence=0.55
    )


@app.post("/solve", response_model=SolveResult)
async def solve_stub():
    """
    V10 giải bài để tạo kết quả mẫu tham chiếu.
    """
    return SolveResult(
        answers=[4],
        reasoning=["Từ x+1=5 → x=4"]
    )


@app.post("/compare", response_model=CompareResult)
async def compare_stub():
    """
    So sánh lời giải của học sinh và V10 (stub).
    """
    return CompareResult(
        score=0.8,
        mistakes=["Thiếu bước biến đổi"],
        correct_rate=80
    )


@app.post("/feedback", response_model=FeedbackResult)
async def feedback_stub():
    """
    Trả về nhận xét của V10.
    """
    return FeedbackResult(
        message_for_student="Làm tốt, chỉ thiếu bước biến đổi trung gian.",
        message_for_teacher="HS hiểu khái niệm nhưng thiếu trình bày.",
        suggestions=["Ôn lại phương trình bậc nhất một ẩn."]
    )


# ------------------------------------------------------
# 3. HEALTH CHECK
# ------------------------------------------------------

@app.get("/health")
async def health_check():
    return {"status": "alive", "version": "stub-1.0"}

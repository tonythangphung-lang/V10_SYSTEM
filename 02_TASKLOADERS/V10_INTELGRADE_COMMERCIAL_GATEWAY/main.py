from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import time

app = FastAPI()

# Cho phép React kết nối với Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/grade")
async def grade_homework(file: File = UploadFile(...)):
    # ĐÂY LÀ NƠI KẾT NỐI VỚI SUPER BRAIN V12 CỦA BẠN
    print(f"Nhận được bài làm: {file.filename}")
    
    # Giả lập thời gian suy nghĩ của AI
    time.sleep(1.5) 
    
    return {
        "student_id": "KTS-TRUONG-001",
        "score": 9.5,
        "confidence": 0.98,
        "tier": "T3_GEMINI",
        "time": 1500,
        "feedback": "Hệ thống đã nhận diện được tư duy logic trong bài làm. Kết nối ổn định!"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

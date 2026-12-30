from services.llm_service import analyze_response_student
from fastapi import FastAPI
from models.ai_student_model import (StudentResponse , StudentRequest)

app = FastAPI(
    description="Student Evaluation API",
    version="1.0.0"
)

@app.get(
    '/',
    tags=["home"]
)
def home():
    return {
        "message" : "Student Evaluation API"
    }

@app.post(
    "/response",
    response_model=StudentResponse,
    tags=["Student"]
)
def analayze_response_students(request:StudentRequest):

    genrate = analyze_response_student(request)
    return genrate
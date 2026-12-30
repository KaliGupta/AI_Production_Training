from fastapi import FastAPI
from services.llm_service import student_analyzer_ai
from models.ai_model import (StudentAIResponse,Student)


app = FastAPI(
    description="Student Analyzer AI",
    version="1.0.0"
)

@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "message":"Student Analyzer AI"
    }

@app.post(
    "/Analysis",
    response_model=StudentAIResponse,
    tags=["StudentResponse"]
)
def ai_student_analyzer(request:Student):

    genrate = student_analyzer_ai(request)

    return genrate
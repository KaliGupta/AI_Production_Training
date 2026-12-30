from fastapi import FastAPI
from models.ai_model import (TrainerFeedbackRequest , TrainerFeedbackResponse)
from services.llm_service import analyze_trainer_feedback


app = FastAPI(
    description="AITrainer Feedback system",
    version="1.0.0"
)

@app.get(
    '/',
    tags=["home"]
)
def home():
    return {
        "message" : "AITrainer Feedback system"
    }

@app.post(
    "/api/v1/genratefeedback",
    response_model=TrainerFeedbackResponse,
    tags=["Feedback"]
)

def analyze_trainer_feedback_AI(request: TrainerFeedbackRequest):

    genrate = analyze_trainer_feedback(request)

    return genrate

from fastapi import FastAPI
from services.llm_service import genrate_response_from_ai
from models.ai_model import (ResponseFromAI,RequestFromAI)

app = FastAPI(
    description="AI Assistent model",
    version="1.0.0"
)

@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "message":"AI Assistent model running"
    }


@app.post(
    "/api/v1/genrate",
    response_model=ResponseFromAI,
    tags=["Response"]
)
def genrate_response_text(request:RequestFromAI):
     genrate = genrate_response_from_ai(request)
     return genrate
from fastapi import FastAPI
from models.ai_model import (ResponseFromAi, RequestFromAi)
from services.ai_service import genrate_response_from_ai

app =  FastAPI(
    description="IT Support Desk AI Assistent",
    version="1.0.0"
)

@app.get(
    '/'
)
def home():
    return{
        "message": "IT Support Desk AI Assistent Home page"
    }

@app.post(
    '/api/v1/genrate',
    response_model=ResponseFromAi,
    tags=["Response"]
)
def genrate_response(request:RequestFromAi):

    genrate = genrate_response_from_ai(request)
    return genrate
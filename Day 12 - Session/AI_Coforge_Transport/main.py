from fastapi import FastAPI
from services.llm_service import process_employee_data
from models.transport_model import (
    TransportResponse,
    EmployeeRequest
)

app = FastAPI(
    description="AI Coforge Transport",
    version="1.0.0"
)

@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "messages" : "AI Coforge Transport"
    }

@app.post(
    "/response",
    response_model=TransportResponse,
    tags=["Transport Response"]
)

def process_employees_data(request:EmployeeRequest):

    genrate = process_employee_data(request)
    return genrate
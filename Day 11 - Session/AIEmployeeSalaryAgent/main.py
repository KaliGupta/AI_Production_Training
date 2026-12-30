from fastapi import FastAPI
from models.salary_model import (
    SalaryResponse,
    SalaryRequest
)
from services.llm_service import calculate_employee_salary

app = FastAPI(
    description="Employee Salary Agent ",
    version="1.0.0"
)

@app.get(
    '/',
    tags=["home"]
)
def home():
    return{
        "message" : "Employee Salary Agent "
    }

@app.post(
    '/salary',
    response_model=SalaryResponse,
    tags=["Employee Salary"]
)
def genrate_response(request:SalaryRequest):

    genrate = calculate_employee_salary(request)
    return genrate
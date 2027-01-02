from fastapi import FastAPI
from workflows.ai_workflow import workflow_graph
from models.employee_models import EmployeeResponse , EmployeeRequest

app = FastAPI(
    description="Coforge AI Employee Management system",
    version="1.0.0"
)

@app.get(
    "/"
)
def home():
    return{
        "message":"Welcome to Coforge AI Employee Management system"
    }

@app.post(
    "/api/employee/ask",
    response_model=EmployeeResponse
)
async def ask_employee(request: EmployeeRequest):

    State = {
        "question":request.question,
        "intent":"",
        "response":""
    }

    result = await workflow_graph.ainvoke(
        State
    )

    return EmployeeResponse(
        question=result["question"],
        selected_agent=result["intent"],
        response=result["response"]
    )
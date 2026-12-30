from fastapi import FastAPI
from models.ai_model import FinalResponseFromAI , RequestLeaveFromAI 
from workflows.ai_workflow import workflow_graph
app = FastAPI(
    description="AI Leave Analyzer",
    version="1.0.0"
)

@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "message" : "AI Leave Analyzer"
    }


@app.post(
    "/api/v1/Response",
    response_model=FinalResponseFromAI,
    tags=["Response"]
)

def genrate_response_from_langgraph(request: RequestLeaveFromAI):

    result = workflow_graph.invoke({
         "employee_name":request.employee_name,
         "department" : request.department,
         "leave_days" : request.leave_days,
         "reason" : request.reason
    })

    response = result["final_response"]

    return response
# from services.llm_service import surgery_analyzer
from fastapi import FastAPI
from models.doctor_model import (
    SurgeryResponse,
    SurgeryRequest
)
from workflow.ai_workflow import workflow_graph

app = FastAPI(
    description="AI Doctor Analyzer",
    version="1.0.0"
)

@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "message":"AI Doctor Analyzer"
    }

@app.post(
    "/api/cardiology/analyze",
    response_model=SurgeryResponse,
    tags=["Analyzer"]
)
def genrate_response(request: SurgeryRequest):

   workflow_input = {
        "patient_id": request.patient_id,
        "patient_name": request.patient_name,
        "doctor_id": request.doctor_id,
        "doctor_name": request.doctor_name,
        "surgery_type": request.surgery_type,
        "surgery_status": request.surgery_status,
        "patient_condition": request.patient_condition,
        "surgery_comments": request.surgery_comments
    }
   
   result = workflow_graph.invoke(workflow_input)

   return result
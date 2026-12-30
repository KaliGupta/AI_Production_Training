from pydantic import BaseModel
 
 
class RequestLeaveFromAI(BaseModel):
    employee_name : str
    department : str
    leave_days : int
    reason : str
 
 
class AIAnalysisResponse(BaseModel):
    leave_category : str
    priority : str
    summary : str
    recommendations : str
    manager_review_required : bool
 
 
class FinalResponseFromAI(BaseModel):
    employee_name : str
    department : str
    leave_days : int
    reason :str
 
 
    leave_category : str
    priority : str
    summary : str
    recommendations : str
   
    manager_review_required : bool
    workflow_status : str
from pydantic import BaseModel

class EmployeeBase(BaseModel):
    employee_name: str
    department: str
    feedback_category: str
    rating: int
    comments: str

class FeedbackCreate(EmployeeBase):
    pass
class FeedbackResponse(EmployeeBase):
    feedback_id: int

    
    





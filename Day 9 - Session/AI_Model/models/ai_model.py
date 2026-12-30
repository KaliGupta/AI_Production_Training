from pydantic import BaseModel
from typing import Literal


class RequestFromAi(BaseModel):
    ticket_id:str
    employee_name:str
    department_name:str
    issue_description:str


class ResponseFromAi(BaseModel):
    priority:Literal['low','high','medium']
    category:str
    business_impact:str
    issue_summary:str
    request_resolution:str
    escalation_required:str
    justification:str


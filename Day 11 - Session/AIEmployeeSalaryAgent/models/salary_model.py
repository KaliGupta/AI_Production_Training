from pydantic import BaseModel , Field
from typing import List , Literal


class SalaryRequest(BaseModel):
    emp_id:str = Field(min_length=2)
    emp_name:str = Field(min_length=2)
    questions:str = Field(min_length=2)

class SalaryResponse(BaseModel):
    emp_id:str
    emp_name:str
    answer:str
    tool_used:List[str]
    message:str
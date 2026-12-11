from pydantic import BaseModel


class LeaveCreate(BaseModel):
    emp_id: int
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int


class LeaveUpdateStatus(BaseModel):
    approval_status: str


class LeaveResponse(BaseModel):
    emp_id: int
    leave_id: int
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int
    approval_status: str

    class Config:
        from_attributes = True
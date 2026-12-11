from fastapi import FastAPI,Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base, engine, SessionLocal
#from config.logger import logger
from schemas.employee_schema import (EmployeeCreate,EmployeeBase,EmployeeResponse)
from schemas.department_schema import (DepartmentCreate,DepartmentResponse)
from services import employee_service, department_service 
from services.employee_service import GetEmployeeById, DeleteEmployee 

try:

    Base.metadata.create_all(bind=engine)
    #logger.info("Database tables created successfully")

except SQLAlchemyError:
    #logger.error("Unable to initialize database tables")
    raise

# CREATE FASTAPI APPLICATION
app = FastAPI(
    title="Employee Department Management API",
    description="FastAPI with MySQL, Logging and Exception Handling",
    version="1.0.0"
)  

#home
@app.get("/",tags=["Application"])
def home():
    return{
        "message":"Employee Department Management API"
    }

#creating employee
@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code = 201,
    tags=["Employees"]
)

def create_employee(request: EmployeeCreate):
    db = SessionLocal()

    try:
        employee =  employee_service.create_employee(request,db)
        response = EmployeeResponse.model_validate(employee)
        return response
    finally:
        db.close()


#Get employee by id
@app.get("/employees",response_model=EmployeeResponse)
def GetEmployeeById(employeeId: int):

    db = SessionLocal()

    try:
        employee = GetEmployeeById(db, employeeId)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return employee

    finally:
        db.close()

# 4. Delete Customer
@app.delete("/employees/{employeeId}",response_model=EmployeeResponse)
def DeleteCustomer(employeeId: int):
    db = SessionLocal()

    try:
        customer = services.DeleteEmployee(db, employeeId)

        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return {
            "message": "Employee deleted successfully"
        }

    finally:
        db.close()


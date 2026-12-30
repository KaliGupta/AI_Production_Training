from fastapi import FastAPI,Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base, engine, SessionLocal
#from config.logger import logger
from schemas.employee_schema import (EmployeeCreate,EmployeeBase,EmployeeResponse)
from schemas.department_schema import (DepartmentCreate,DepartmentResponse)
from services import employee_service, department_service 
from services.employee_service import  get_employee_by_id , delete_Employee
from services.department_service import get_department_by_id,get_all_department,create_department,get_departments_by_employeeid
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

# Home
@app.get("/",tags=["Application"])
def home():
    return{
        "message":"Employee Department Management API"
    }

# Creating employee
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


# Get employee by id
@app.get(
    "/employees",
    status_code=201,
    tags=["Employees"]
)
def GetEmployeeById(employeeId: int):

    db = SessionLocal()
    
    try:
        employee = get_employee_by_id(employeeId, db)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return employee

    finally:
        db.close()


# Delete Employee
@app.delete(
    "/employees/{employeeId}",
    status_code=201,
    tags=["Employees"]
)
def DeleteEmployee(employeeId: int):
    db = SessionLocal()

    try:
        employee = delete_Employee(employeeId, db)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return {
            "message": "Employee deleted successfully"
        }

    finally:
        db.close()

# Update Employee
@app.put(
    "/employees/{employeeId}",
    response_model=EmployeeResponse,
    tags=["Employees"],
)
def update_employees(employeeId: int, request: EmployeeResponse):
    db = SessionLocal()
    try:
        return employee_service.update_employee(employeeId, request, db)
    finally:
        db.close()




# 1.Create Department

@app.post(
    "/departments",
    response_model=DepartmentResponse,
    status_code=200,
    tags=["Departments"]
)

def create_departments(request:DepartmentCreate):
    db = SessionLocal()

    try:
        department = create_department(request, db)
        return DepartmentResponse.model_validate(department)
    finally:
        db.close()


# 2.Get all departments

@app.get(
    "/departments",
    response_model=list[DepartmentResponse],
    tags=["Departments"]
)

def get_all_departments():
    db = SessionLocal()
    try:
        departments = get_all_department(db)
        return[
            DepartmentResponse.model_validate(departments)
            for departments in departments
        ]
    finally:
        db.close()


# 3.Get all departments by id

@app.get(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"]
)

def get_departments_by_id(department_id:int):
    db = SessionLocal()
    try:
        return get_department_by_id(department_id,db)
    finally:
        db.close()


# 4.Get Departments by employee id
@app.get(
    "/departments/{employee_id}/departments",
    response_model=list[DepartmentResponse],
    tags=["Departments"]
)

def get_departments_by_id(employee_id:int):
    db = SessionLocal()
    try:
        return get_departments_by_employeeid(employee_id,db)
    finally:
        db.close()

# 5.Update Department
@app.put(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"],
)
def update_department(department_id: int, request: DepartmentResponse):
    db = SessionLocal()
    try:
        return department_service.update_department(department_id, request, db)
    finally:
        db.close()


# 6.Delete Department
@app.delete(
    "/departments/{department_id}",
    status_code=200,
    tags=["Departments"]
)

def DeleteDepartment(department_id: int):
    db = SessionLocal()

    try:
        department = department_service.delete_department(department_id, db)

        if department is None:
           return {
               "message": "Department not found" 
           }

        return {
            "message": "Department deleted successfully"
        }

    finally:
        db.close()

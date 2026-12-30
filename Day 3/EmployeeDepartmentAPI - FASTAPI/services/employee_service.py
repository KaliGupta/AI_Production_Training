from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError , IntegrityError
from models.employee_model import Employee
from schemas.employee_schema import (EmployeeCreate,EmployeeResponse)
#from config.logger import logger


# create employee
def create_employee(request: EmployeeCreate, db:Session):
    try:
        #check whether employee email already exist
        existing_employee = db.query(Employee).filter(
            Employee.email == request.email).first()

        if existing_employee:
            #logger.warning("Employee email already exists")

            raise HTTPException(status_code =409, detail="Employee email")

        #create employee object
        employee = Employee(
            employee_name=request.employee_name,
            email=request.email,
            salary=request.salary,
            city=request.city
        )


        #add employee to database session
        db.add(employee)
        #save employee record in mysql
        db.commit()
        #refresh employee object to get generated id
        db.refresh(employee)

        return employee

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Employee data already exists or conflicts"
        )

    except SQLAlchemyError:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Unable to Create employee"
        )

# get employee by id
def get_employee_by_id( employee_id:int, db:Session):
        employee = db.query(Employee).filter(
                Employee.employee_id == employee_id
            ).first()
        return employee


# update employee
def update_employee(employee_id: int,request:EmployeeResponse,db:Session):

    try:
        employee = get_employee_by_id(employee_id,db)

        employee.employee_name = request.employee_name
        employee.email=request.email,
        employee.salary=request.salary,
        employee.city=request.city
        db.commit()

        db.refresh(employee)
        return employee
    
    finally:
         pass


    
# delete Employee
def delete_Employee(employee_id: int, db: Session):
    employee = get_employee_by_id(employee_id,db)

    if employee is None:
        return None

    db.delete(employee)
    db.commit()

    return employee
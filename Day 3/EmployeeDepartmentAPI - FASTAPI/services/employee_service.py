from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError , IntegrityError
from models.employee_model import Employee
from schemas.employee_schema import (EmployeeCreate,EmployeeBase,EmployeeResponse)
#from config.logger import logger


#create employee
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

#get employee by id
def GetEmployeeById(request: EmployeeResponse, Employee_id:int, db:Session):
        return db.query(Employee).filter(
                Employee.employee_id == Employee_id
            ).first()
#update 
#delete
def DeleteEmployee(request:EmployeeResponse, db: Session, Employee_id: int):
    employee = GetEmployeeById(db, Employee_id)

    if employee is None:
        return None

    db.delete(employee)
    db.commit()

    return employee
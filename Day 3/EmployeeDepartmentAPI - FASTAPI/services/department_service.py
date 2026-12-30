from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError , IntegrityError
from models.department_model import Department
from schemas.department_schema import (DepartmentBase,DepartmentCreate)
from services.employee_service import get_employee_by_id
#from config.logger import logger

# 1. Create Department

def create_department(
        request: DepartmentCreate,
        db:Session
):

    try:
        get_employee_by_id(request.employee_id,db)
        department = Department(
            department_name = request.department_name,
            location=request.location,
            employee_id=request.employee_id
        )

        db.add(department)
        db.commit()
        db.refresh(department)
        #logger.info(f"Department created: {department.department_Id}")
        return department

    except IntegrityError:

        db.rollback()
        #logger.warning("Department data conflict")

    except SQLAlchemyError:

        db.rollback()
        db.refresh(department)
        #logger.info(f"Department created: {department.department_Id}")
        return department


# 2. Get all department

def get_all_department(db: Session):

    try:
        departments = db.query(Department).all()

        #logger.info(f"Total Departments retrieved: {len(departments)}")

        return departments
    except SQLAlchemyError:
        db.rollback()


# 3. Get Department by id

def get_department_by_id(department_id:int, db:Session):
    department = db.query(Department).filter(Department.department_id == department_id).first()
    if department is None:
        #logger.warning(f'Department not found: {department_id}')
        #logger.info(f'Department retrieved: {department_id}')
        return HTTPException(status_code=404, detail="Department not found")
    return department

# 4. Get Departments by employee id
def get_departments_by_employeeid(employee_id,db:Session):
    get_employee_by_id(employee_id, db)
    departments = db.query(Department).filter(Department.employee_id == employee_id)
    #logger.info(f"Departments retrieved for employee: {employee_id}")
    return departments

# 5. Update Department
def update_department(department_id: int,request:DepartmentCreate,db:Session):

    try:
        department = get_department_by_id(department_id,db)

        get_employee_by_id(request.employee_id,db)

        department.department_name = request.department_name
        department.location = request.location
        department.employee_id = request.employee_id
        db.commit()

        db.refresh(department)
        return department
    
    finally:
         pass


# 6. Delete Department
def delete_department(department_id: int,db:Session):

    try:
        department = get_department_by_id(department_id,db)
        db.delete(department)
        db.commit()
        #logger.info(f'Department deleted: {department_id}')
        return{
            "message":"Department deleted successfully"
        }

    except SQLAlchemyError:
        db.rollback()
        #logger.error("Error while deleting department")
        raise HTTPException(status_code=500,detail="Unable to delete department")
from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError , IntegrityError
from models.customer_model import Customer
from schemas.customer_schema import (CustomerResponse,CustomerCreate)
#from config.logger import logger


# Create employee
def create_customer(request: CustomerCreate, db:Session):
    try:
        #check whether employee email already exist
        existing_customer = db.query(Customer).filter(
            Customer.email == request.email).first()

        if existing_customer:
            #logger.warning("Employee email already exists")

            raise HTTPException(status_code =409, detail="Customer already exist")

        #create employee object
        customer = Customer(
            customer_name=request.customer_name,
            description=request.description,
            status=request.status
        )


        #add employee to database session
        db.add(Customer)
        #save employee record in mysql
        db.commit()
        #refresh employee object to get generated id
        db.refresh(Customer)

        return Customer

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Customer data already exists or conflicts"
        )

    except SQLAlchemyError:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Unable to Create Customer"
        )


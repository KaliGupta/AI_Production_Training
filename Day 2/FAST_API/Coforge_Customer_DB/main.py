from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError

from config.database import Base, engine, sessionlocal
from models.customer_model import Customer
#from config.logging_config import logger

from schemas.customer_schema import(
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from services import customer_service as service
app = FastAPI(
    title="Coforge Customer Management API",
    version="1.0.0",
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Home route
@app.get("/")
def home():
    return {"message": "Welcome to Coforge Customer Management API"}

# Get all customers
@app.get("/customers", response_model=list[CustomerResponse])
def GetAllCustomers():
    # logger.info("GetAllCustomer API called")

    db = sessionlocal()
    try:
        customers = service.GetAllCustomers(db)
        return customers
    finally:
        db.close()

# 2. Get customer by id 
@app.get("/customers/{customerId}",response_model=CustomerResponse)
def GetCustomerById(customerId: int):

    db = sessionlocal()

    try:
        customer = service.GetCustomerById(db, customerId)

        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        return customer

    finally:
        db.close()

# 3. Add Customer
@app.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=201
)

def AddCustomer(customer: CustomerCreate):

    db = sessionlocal()

    try:
        new_customer = service.AddCustomer(db, customer)
        return new_customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Customer email already exists"
        )
    finally:
        db.close()


# 4. Delete Customer
@app.delete("/customers/{customerId}")
def DeleteCustomer(customerId: int):
    db = sessionlocal()

    try:
        customer = service.DeleteCustomer(db, customerId)

        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        return {
            "message": "Customer deleted successfully"
        }

    finally:
        db.close()


# 5.Update Customer
@app.put(
    "/customers/{customerId}",
    response_model=CustomerResponse
)

def UpdateCustomer(
    customerId: int,
    customer: CustomerUpdate
):

    db = sessionlocal()


    try:
        updated_customer = service.UpdateCustomer(
            db,
            customerId,
            customer
        )

        if updated_customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        return updated_customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Customer email already exists"
        )

    finally:
        db.close()
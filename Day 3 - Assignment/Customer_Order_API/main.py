from fastapi import FastAPI,Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base, engine, SessionLocal
#from config.logger import logger
from schemas.customer_schema import (CustomerCreate,CustomerResponse)
from schemas.order_schema import (OrderBase,OrderResponse)
from services import customer_service, order_service
from services.customer_service import  create_customer
from services.order_service import get_department_by_id,get_all_department,create_department,get_departments_by_employeeid
try:

    Base.metadata.create_all(bind=engine)
    #logger.info("Database tables created successfully")

except SQLAlchemyError:
    #logger.error("Unable to initialize database tables")
    raise

# CREATE FASTAPI APPLICATION
app = FastAPI(
    title="Customer & Order Management API",
    description="FastAPI with MySQL, Logging and Exception Handling",
    version="1.0.0"
)  

# Home
@app.get("/",tags=["Application"])
def home():
    return{
        "message":"Customer & Order Management API"
    }

# Creating employee
@app.post(
    "/employees",
    response_model=CustomerResponse,
    status_code = 201,
    tags=["Customers"]
)

def create_customer(request: CustomerCreate):
    db = SessionLocal()

    try:
        customer =  customer_service.create_customer(request,db)
        response = CustomerResponse.model_validate(customer)
        return response
    finally:
        db.close()



from services import trainee_service as service
from fastapi import FastAPI, HTTPException
from config.database import Base, SessionLocal, engine
from schemas.trainee_schema import TrainerResponse, TrainerCreate
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from models.trainee_model import Trainer

app = FastAPI(
    title="Employee Feedback Management",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.get('/')
def home():
    return {"message": "Trainer Management API"}


@app.post(
    '/Trainer',
    response_model=TrainerResponse,   
    status_code=201
)
def Trainer_Create(data: TrainerCreate):
    db = SessionLocal()

    try:
        feedback = service.create_trainee(db, data)
        return feedback

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Trainer already exists"
        )

    finally:
        db.close()

@app.get(
        '/Trainer',
        response_model=TrainerResponse,
        status_code=201
)
def Get_All_Trainer_By_Id(db:Session):

    return db.query(Trainer).filter(
        Trainer.CustomerId == customerId
    ).first()


from services import employee_service as service
from fastapi import FastAPI, HTTPException
from config.database import Base, SessionLocal, engine
from schemas.employee_schema import FeedbackResponse, FeedbackCreate
from sqlalchemy.exc import IntegrityError

app = FastAPI(
    title="Employee Feedback Management",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.get('/')
def home():
    return {"message": "Employee Feedback Management API"}


@app.post(
    '/feedback',
    response_model=FeedbackResponse,   
    status_code=201
)
def Feedback_Create(data: FeedbackCreate):
    db = SessionLocal()

    try:
        feedback = service.create_feedback(db, data)
        return feedback

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Feedback already exists"
        )

    finally:
        db.close()
from schemas.employee_schema import FeedbackResponse , FeedbackCreate
from sqlalchemy.orm import Session
from models.employee_model import Feedback


def create_feedback(db: Session, data: FeedbackCreate):
    feedback = Feedback(
        employee_name=data.employee_name,
        department=data.department,
        feedback_category=data.feedback_category,
        rating=data.rating,
        comments=data.comments
    )

    db.add(feedback)
    db.commit()
    db.refresh(feedback)
    return feedback

def get_all_feedback(db:Session ):
    return db.query(FeedbackResponse).all()

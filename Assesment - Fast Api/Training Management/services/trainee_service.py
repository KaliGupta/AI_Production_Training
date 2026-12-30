from schemas.trainee_schema import TrainerResponse,TrainerCreate
from sqlalchemy.orm import Session
from models.trainee_model import Trainer


def create_trainee(db: Session, data: TrainerCreate):
    Trainerr = Trainer(
        trainer_name=data.trainer_name,
        trainer_email=data.trainer_email,
        trainer_technology=data.trainer_technology,
        trainer_experience=data.trainer_experience,
        trainer_city=data.trainer_city,
        trainer_Hourlylate=data.trainer_Hourlylate
    )

    db.add(Trainerr)
    db.commit()
    db.refresh(Trainerr)
    return Trainerr

def get_all_feedback(db:Session ):
    return db.query(TrainerResponse).all()

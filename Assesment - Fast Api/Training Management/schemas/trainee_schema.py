from models.trainee_model import Trainer

from pydantic  import BaseModel



class TrainerBase(BaseModel):

    trainer_name:str
    trainer_email:str
    trainer_technology:str
    trainer_experience:str
    trainer_city:str
    trainer_Hourlylate:int

class TrainerCreate(TrainerBase):
    pass 

class TrainerResponse(TrainerBase):
    trainer_id:int
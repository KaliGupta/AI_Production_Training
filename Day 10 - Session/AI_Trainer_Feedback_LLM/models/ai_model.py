from pydantic import BaseModel , Field
from typing import List


class TrainerFeedbackRequest(BaseModel):
    trainer_name:str
    learner_name:str
    trainer_topic:str
    trainer_rating:int=Field(ge=1, le=5)
    trainer_feedback:str


class TrainerFeedbackResponse(BaseModel):
    trainer_name:str
    learner_name:str
    trainer_topic:str
    trainer_rating:str
    performance_level:str
    strength:List[str]
    Recommendation:List[str]
    improvement_areas:List[str]
    overall_summary:str

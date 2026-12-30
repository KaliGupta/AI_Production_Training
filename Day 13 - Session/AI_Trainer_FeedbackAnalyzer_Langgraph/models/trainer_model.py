from pydantic import BaseModel , Field
from typing import Literal , List

class TrainerFeedbackRequest(BaseModel):
    trainer_name:str = Field(min_length=2)
    learner_name:str
    trainer_topic:List[str]
    rating:int
    feedback:str

class TrainerFeedbackResponse(BaseModel):
    trainer_name:str
    sentiments:Literal["Positive" , "Negative" , "Neutral"]
    performance_level:Literal["Excellent"  , "Very Good" , "Average" , "Needs Improvements"]
    strengths:List[str]
    improvement_areas:str
    recommendations:str
    overall_summary:str
    action_taken:str

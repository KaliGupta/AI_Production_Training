from pydantic import BaseModel
from typing import List

class Student(BaseModel):
    studentId:int
    studentName:str
    course:str
    semester:int
    percentage:float
    primarySkill:str
    careerGoal:str


class StudentAnalysis(BaseModel):
    studentName:str
    course:str
    semester:int
    percentage:float
    primarySkill:str
    careerGoal:str
    academicPerformance:str
    technicalAssesment:str
    recommendedLearning:List[str]
    careerRecommendation:List[str]
    interviewRecommendation:List[str]


class StudentAIResponse(BaseModel):
    studentId:int
    studentName:str
    promptingTechnique: str= "One-Shot Prompting"
    aIAnalysis:StudentAnalysis
    

from fastapi import FastAPI
from models.trainer_model import (
    TrainerFeedbackResponse,
    TrainerFeedbackRequest
)
from workflow.ai_workflow import workflow_graph

app = FastAPI(
    description="Trainer Feedback Analyzer",
    version="1.0.0"
)

@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "message" : "Trainer Feedback Analyzer"
    }

@app.post(
    "/api/v1/TrainerFeedback",
    response_model=TrainerFeedbackResponse,
    tags=["Response"]
)

# def genrate_response(request: TrainerFeedbackRequest):

#     result = workflow_graph.invoke({
#         "trainer_name" : request.trainer_name,
#         "learner_name" : request.learner_name,
#         "trainer_topic" : request.trainer_topic,
#         "rating" : request.rating,
#         "feedback" : request.feedback
#     })

#     return {
#         TrainerFeedbackResponse(
#             trainer_name=result["trainer_name"],
#             sentiments=result["sentiments"],
#             performance_level=result["performance_level"],
#             strengths=result["strengths"],
#             improvement_areas=result["improvement_areas"],
#             recommendations=result["recommendations"],
#             overall_summary=result["overall_summary"],
#             action_taken=result["action_taken"]
#         )
#     }

def generate_response(request:TrainerFeedbackRequest):
 
    result = workflow_graph.invoke({
    "trainer_name": request.trainer_name,
    "trainer_topic": request.trainer_topic,
    "learner_name": request.learner_name,
    "rating": request.rating,
    "feedback": request.feedback,
})
 
    return(
        TrainerFeedbackResponse(
            trainer_name=result["trainer_name"],
            sentiments=result["sentiments"],
            performance_level=result["performance_level"],
            strengths=result["strengths"],
            improvement_areas=result["improvement_areas"],
            recommendations=result["recommendations"],
            overall_summary=result["overall_summary"],
            action_taken=result["action_taken"]
        )
    )
 
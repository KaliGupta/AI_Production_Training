from langgraph.graph import StateGraph , START , END
from typing import TypedDict , List
from services.llm_service import analyze_trainer_feedback
from models.trainer_model import (
    TrainerFeedbackResponse,
    TrainerFeedbackRequest
)

class TrainingFeedbackState(TypedDict):
    trainer_name:str
    learner_name:str
    trainer_topic:List
    rating:int
    feedback:str
    sentiments:str
    performance_level:str
    strengths:List
    improvement_areas:str
    recommendations:str
    overall_summary:str
    action_taken:str

def analyze_training_feedback_node(State: TrainingFeedbackState):

    request = TrainerFeedbackRequest(
        trainer_name=State["trainer_name"],
        learner_name=State["learner_name"],
        trainer_topic=State["trainer_topic"],
        rating=State["rating"],
        feedback=State["feedback"]
    )

    result = analyze_trainer_feedback(request)

    return{
        "sentiments":result.sentiments,
        "performance_level":result.performance_level,
        "strengths":result.strengths,
        "improvement_areas":result.improvement_areas,
        "recommendations":result.recommendations,
        "overall_summary":result.overall_summary,
        "action_taken":result.action_taken
    }

def check_trainer_performance_level(State: TrainingFeedbackState):
    if State["performance_level"] == "Needs Improvements":
        return "change trainer"

    return "continue trainer"

def change_trainer_node(State: TrainingFeedbackState):
    return{
        "action_taken":"change trainer"
    }

def continue_trainer_node(State : TrainingFeedbackState):
    return{
        "action_taken":"continue trainer"
    }

# create the workflow
workflow = StateGraph(TrainingFeedbackState)

workflow.add_node("analyze_training_feedback_node" , analyze_training_feedback_node)
workflow.add_node("change_trainer_node", change_trainer_node)
workflow.add_node("continue_trainer_node",continue_trainer_node)

workflow.add_edge(START , "analyze_training_feedback_node"),
workflow.add_conditional_edges("analyze_training_feedback_node", check_trainer_performance_level,
{
    "change_trainer_node",change_trainer_node,
    "continue_trainer_node",continue_trainer_node
})

workflow.add_edge("change_trainer_node", END)
workflow.add_edge("continue_trainer_node" , END)

workflow_graph = workflow.compile()

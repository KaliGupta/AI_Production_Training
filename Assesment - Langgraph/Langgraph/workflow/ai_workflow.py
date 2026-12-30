from services.llm_service import surgery_analyzer
from langgraph.graph import StateGraph , START , END
from typing import TypedDict , List
from models.doctor_model import SurgeryRequest , SurgeryResponse

class DoctorState(TypedDict):

        patient_id: str 
        patient_name: str 
        doctor_id: str 
        doctor_name: str 
        surgery_type: str  
        patient_condition: List 
        surgery_comments: str
        surgery_status: List
        doctor_performance: str 
        change_doctor_recommended: bool 
        final_decision: str 
        comments: str 
        recommendations: str

def surgery_analyzer_node(State :DoctorState):
        request = SurgeryRequest(
                patient_id = State["patient_id"] ,
                patient_name = State["patient_name"],
                doctor_id = State["doctor_id"],
                doctor_name = State["doctor_name"] ,
                surgery_status = State["surgery_status"],
                surgery_type = State["surgery_type"],  
                patient_condition = State["patient_condition"],
                surgery_comments = State["surgery_comments"],
        )

        result = surgery_analyzer(request)

        return{
             "patient_id": result.patient_id, 
             "patient_name": result.patient_name,
              "doctor_name": result.doctor_name, 
              "surgery_status": result.surgery_status,
              'doctor_performance': result.doctor_performance ,
              "change_doctor_recommended": result.change_doctor_recommended ,
              "final_decision": result.final_decision,
              "comments": result.comments ,
               "recommendations": result.recommendations   
        }

def pateint_continue_node(State :DoctorState):
        return{
                "workflow_status":"Pateint should continue with surgeon"
        }

def pateint_not_continue_node(State :DoctorState):
        return{
                "workflow_status":"Pateint should not continue with surgeon"
        }

def decide_node(State : DoctorState):
        decision = State["final_decision"].lower()

        if decision == "Approved":
                return "pateint_continue_node"
        else:
                return "pateint_not_continue_node"


def final_response_node(State : DoctorState):
    print("Final response ...")

    final_response = {
        "patient_id": State["patient_id"],
        "patient_name": State["patient_name"],
        "doctor_name": State["doctor_name"],
        "doctor_id": State["doctor_id"],
        "surgery_type": State["surgery_type"],
        "surgery_status": State["surgery_status"],
        "patient_condition": State["patient_condition"],
        "surgery_comments": State["surgery_comments"],
        "doctor_performance": State["doctor_performance"],
        "change_doctor_recommended": State["change_doctor_recommended"],
        "final_decision": State["final_decision"],
        "comments": State["comments"],
        "recommendations": State["recommendations"],
    }

    return {"final_response": final_response}

        

workflow = StateGraph(DoctorState)

workflow.add_node("surgery_analyzer_node",surgery_analyzer_node)
workflow.add_node("pateint_continue_node",pateint_continue_node)
workflow.add_node("pateint_not_continue_node",pateint_not_continue_node)
workflow.add_node("decide_node",decide_node)
workflow.add_node("final_response_node",final_response_node)

workflow.add_edge(START , "surgery_analyzer_node")
workflow.add_conditional_edges("surgery_analyzer_node",
                               decide_node,
                               {
                                 "pateint_continue_node":"pateint_continue_node",
                                 "pateint_not_continue_node":"pateint_not_continue_node"
                               })

workflow.add_edge("pateint_continue_node","final_response_node")
workflow.add_edge("pateint_not_continue_node","final_response_node")
workflow.add_edge("final_response_node",END)

workflow_graph = workflow.compile()



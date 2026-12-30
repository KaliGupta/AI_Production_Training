from typing import TypedDict
from langgraph.graph import StateGraph , START , END
from models.ai_model import (RequestLeaveFromAI )
from services.llm_service import analysis_leave_AI

class LeaveState(TypedDict):
    employee_name : str
    department : str
    leave_days : int
    reason : str
    leave_category : str
    priority : str
    summary : str
    recommendations : str
    manager_review_required : bool
    workflow_status : str
    final_response:dict


def analyze_leave_request_node(State : LeaveState):
    request = RequestLeaveFromAI(
         employee_name= State["employee_name"],
         department = State["department"],
         leave_days = State["leave_days"],
         reason = State["reason"]

    )

    result = analysis_leave_AI(request)

    return{
         "leave_category" : result.leave_category,
         "priority" : result.priority,
         "summary" : result.summary,
         "recommendations" : result.recommendations,
         "manager_review_required" :result.manager_review_required
    }

def auto_approval_leave_node(State : LeaveState):
    print("Auto approval and approval required from message.")
    return {
        "workflow_status" : "Auto Approval and approval required from manager."
    }

def manager_review_node(State : LeaveState):
    return{
        "workflow_status" : "Manager review required."
    }

def hr_review_node(State :  LeaveState):
    return{
        "workflow_status" : "HR review required."
    }

def route_by_prority(State : LeaveState):
    priority = State["priority"].lower()

    if priority == "low":
        return "auto_approval_leave_node"

    elif priority == "medium":
        return "manager_review_node"
    else:
        return "hr_review_node"

def final_response_node(State : LeaveState):
    print("Final response ...")

    final_response = {
         "employee_name": State["employee_name"],
         "department" : State["department"],
         "leave_days" : State["leave_days"],
         "reason" : State["reason"],
         "leave_category" : State["leave_category"],
         "priority" : State["priority"],
         "summary" : State["summary"],
         "recommendations" : State["recommendations"],
         "manager_review_required" : State["manager_review_required"],
         "workflow_status" : State["workflow_status"]

   }

    return {
        "final_response" : final_response
    }

workflow = StateGraph(LeaveState)

workflow.add_node("analyze_leave_request_node",analyze_leave_request_node)
workflow.add_node("auto_approval_leave_node",auto_approval_leave_node)
workflow.add_node("manager_review_node" ,manager_review_node)
workflow.add_node("hr_review_node" ,hr_review_node)
workflow.add_node("route_by_prority" ,route_by_prority)
workflow.add_node("final_response_node" ,final_response_node)

workflow.add_edge(START , "analyze_leave_request_node")
workflow.add_conditional_edges("analyze_leave_request_node" ,
                                route_by_prority,
                               {
                                   "auto_approval_leave_node":"auto_approval_leave_node",
                                   "hr_review_node":"hr_review_node",
                                   "manager_review_node":"manager_review_node"
                               },)

workflow.add_edge("auto_approval_leave_node","final_response_node")
workflow.add_edge("hr_review_node","final_response_node")
workflow.add_edge("manager_review_node" , "final_response_node")

workflow.add_edge("final_response_node" , END)

workflow_graph = workflow.compile()
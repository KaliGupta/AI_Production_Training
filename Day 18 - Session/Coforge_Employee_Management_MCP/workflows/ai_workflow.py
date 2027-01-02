from typing import TypedDict
from agents.employee_agent import create_employee_agent
from agents.leave_agent import create_leave_agent
from agents.salary_agent import create_salary_agent
from agents.supervisor_agent import supervisor_agent
from mcp_clients.employee_mcp_client import get_mcp_tools
from langgraph.graph import StateGraph , START , END

# step1. create langgraph node
class EmployeeState(TypedDict):
    question:str
    intent:str
    response:str

#step2. create employee node
async def employee_node(state: EmployeeState):

    tools = await get_mcp_tools()

    agent = create_employee_agent(tools)

    result = await agent.ainvoke({
        "messages":[
            ("user",state["question"])
        ]
    })

    response = result["messages"][-1].text

    return{
        "response":response
    }

#step3. create leave node
async def leave_node(state: EmployeeState):

    tools = await get_mcp_tools()

    agent = create_leave_agent(tools)

    result = await agent.ainvoke({
        "messages":[
            ("user",state["question"])
        ]
    })

    response = result["messages"][-1].text

    return{
        "response":response
    }

#step4. create salary node
async def salary_node(state: EmployeeState):

    tools = await get_mcp_tools()

    agent = create_salary_agent(tools)

    result = await agent.ainvoke({
        "messages":[
            ("user",state["question"])
        ]
    })

    response = result["messages"][-1].text

    return{
        "response":response
    }

#step5. create uknown agent
def unknown_node(state: EmployeeState):

    return{
        "response": (
            "Please ask one question related to"
            "employee details, leave balance"
            "or salary information."
        )
    }

def route_agent(state: EmployeeState):

    return state["intent"]

workflow = StateGraph(EmployeeState)

workflow.add_node("supervisor", supervisor_agent)

workflow.add_node("employee", employee_node)

workflow.add_node("leave",leave_node)

workflow.add_node("salary",salary_node)

workflow.add_node("unknown",unknown_node)

workflow.add_edge(START , "supervisor")

workflow.add_conditional_edges(
    "supervisor",

    route_agent,
    {
        "employee":"employee",
        "leave":"leave",
        "salary":"salary",
        "unknown":"unknown"
    }
)

workflow.add_edge("employee", END)

workflow.add_edge("leave",END)

workflow.add_edge("salary",END)

workflow.add_edge("unknown",END)

workflow_graph = workflow.compile()

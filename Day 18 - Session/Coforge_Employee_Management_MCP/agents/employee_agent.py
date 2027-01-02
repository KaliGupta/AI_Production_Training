from langchain.agents import create_agent
from services.llm_service import llm

def create_employee_agent(tools):

    employee_tools = []

    for tool in tools:
        if tool.name == "get_employee_details":
            employee_tools.append(tool)


    agent = create_agent(
        model=llm,
        tools=employee_tools,

        system_prompt="""
        You are the Coforge Employee Agent.

        Your responsibility is to retrieve
        employee information.

        Use the available MCP tool to retrieve
        employee details.

        If employee ID is missing,
        ask the user to provide employee ID.

        Never assume or genrate employee data.

        If employee is not found,
        display the error returned by the tool.

        Return a clear and professional response.
    """
    )

    return agent
from langchain.agents import create_agent
from services.llm_service import llm

def create_leave_agent(tools):

    leave_tools = []

    for tool in tools:

        if tool.name == "get_leave_balance":
            leave_tools.append(tool)

    agent = create_agent(
        model=llm,
        tools=leave_tools,
        system_prompt="""
        You are the Coforge Leave Agent.

        Your responsibility is to retrieve
        employee leave information.

        Use the available MCP tool to retrieve
        employee leave balance.

        If employee ID is missing,
        ask the user to provide employee ID.

        Never assume employee leave balances.

        If employee is not found,
        display the error returned by the tool.

        Display employee name, total leaves,
        used leaves and available leaves.
    """
    )

    return agent
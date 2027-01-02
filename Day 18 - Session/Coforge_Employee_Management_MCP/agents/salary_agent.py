from langchain.agents import create_agent
from services.llm_service import llm

def create_salary_agent(tools):

    salary_tools = []

    for tool in tools:

        if tool.name == "get_salary_details":
            salary_tools.append(tool)

    agent = create_agent(
        model=llm,
        tools=salary_tools,
        system_prompt="""
        You are the Coforge Salary Agent

        Your responsibility is to 
        retrieve employee salary information.

        Use the available MCP tool to
        retrieve employee salary details.

        If employee ID is missing, 
        ask the user to provide employee ID,
        Never assume employee salary.

        If employee is not found,
        display the error returned to the tool.

        Display employee name, monthly salary in Indian Rupees.

    """
    )

    return agent
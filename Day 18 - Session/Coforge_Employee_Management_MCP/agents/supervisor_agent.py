from services.llm_service import llm
from models.employee_models import IntentResponse

async def supervisor_agent(state):

    question = state["question"]

    prompt = f"""
    You are the Coforge Supervisor Agent.

    Identify the intent of the user question.

    Select only one of the following intents:

    employee:
    Questions related to employee name,
    department, designation or employee details.

    leave:
    Questions related to total leaves,
    used leaves or available leave balance.

    salary:
    Questions related to monthly salary
    or annual salary.

    unknown:
    Questions unrelated to employee management,
    unsupported requests or questions requiring
    more than on category.

    User Question:
    {question}
    """

    structured_llm = llm.with_structured_output(
        IntentResponse,
        method="function_calling"
    )

    result = await structured_llm.ainvoke(prompt)

    return{
        "intent": result.intent
    }
from agents.salary_agent import salary_create_agent
from models.salary_model import (
    SalaryResponse,
    SalaryRequest
)
from prompts.salary_prompt import (
    HUMAN_PROMPT
)

agent = salary_create_agent()

def calculate_employee_salary(request: SalaryRequest) -> SalaryResponse:
    user_prompt = HUMAN_PROMPT.format(
        emp_id = request.emp_id,
        emp_name = request.emp_name,
        questions = request.questions
    )
    result = agent.invoke({
        "messages":[
            {
            "role":"user",
            "content":user_prompt
            }
        ]
    })


    return result["structured_response"]
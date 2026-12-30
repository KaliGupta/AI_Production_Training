from models.ai_model import (RequestFromAi , ResponseFromAi)
from config.settings import (AZURE_OPENAI_APIKEY,AZURE_OPENAI_DEPLOYMENTNAME,AZURE_OPENAI_ENDPOINT)
from openai import OpenAI
from prompts.ai_prompt import (HUMAN_PROMPT,SYSTEM_PROMPT)

llm = OpenAI(
    api_key=AZURE_OPENAI_APIKEY,
    base_url=f"{AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1/"
)

def genrate_response_from_ai(request: RequestFromAi) -> ResponseFromAi:

    user_prompt = HUMAN_PROMPT.format(
         ticket_id = request.ticket_id,
         employee_name = request.employee_name,
         department_name = request.department_name,
         issue_description = request.issue_description
    )

    response = llm.responses.parse(
        model=AZURE_OPENAI_DEPLOYMENTNAME,
        input=user_prompt,
        instructions=SYSTEM_PROMPT,
        text_format=ResponseFromAi
        
    )

    structured_response = response.output_parsed
    return structured_response
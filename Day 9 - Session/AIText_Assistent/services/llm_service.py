from config.settings import (AZURE_OPENAI_APIKEY, AZURE_OPENAI_DEPLOYMENTNAME, AZURE_OPENAI_ENDPOINT)
from models.ai_model import (RequestFromAI , ResponseFromAI)
from prompts.ai_prompt import (HUMAN_PROMPT , SYSTEM_PROMPT)
from openai import OpenAI

# creating the llm
llm = OpenAI(
    api_key=AZURE_OPENAI_APIKEY,
    base_url=f"{AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1/"
) 

def genrate_response_from_ai(request: RequestFromAI) -> ResponseFromAI:

    user_prompt = HUMAN_PROMPT.format(
        instruction = request.instruction
    )

    response = llm.responses.parse(
        model=AZURE_OPENAI_DEPLOYMENTNAME,
        input=user_prompt,
        instructions=SYSTEM_PROMPT,
        text_format=ResponseFromAI
    )

    structured_response = response.output_parsed

    return structured_response





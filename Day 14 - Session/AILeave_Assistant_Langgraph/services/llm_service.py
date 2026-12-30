from config.database import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    AZURE_OPENAI_ENDPOINT
)
from models.ai_model import (
    RequestLeaveFromAI,
    AIAnalysisResponse,
    FinalResponseFromAI
)
from prompts.ai_prompt import (
    SYSTEM_PROMPT,
    HUMAN_PROMPT
)
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = AzureChatOpenAI(
    azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION
)

llm_structured = llm.with_structured_output(AIAnalysisResponse)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system",SYSTEM_PROMPT),
        ("human",HUMAN_PROMPT)
    ]
)

chain = prompt | llm_structured

def analysis_leave_AI(request:RequestLeaveFromAI) -> FinalResponseFromAI:

    result = chain.invoke({
        "employee_name":request.employee_name,
        "department" : request.department,
        "leave_days" : request.leave_days,
        "reason" : request.reason
    })

    response = AIAnalysisResponse(
             **result.model_dump())

    return response


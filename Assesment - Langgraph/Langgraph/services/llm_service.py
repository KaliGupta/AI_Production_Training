from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    AZURE_OPENAI_ENDPOINT
)
from models.doctor_model import (
    SurgeryRequest,
    SurgeryResponse
)
from prompts.doctor_prompt import(
    SYSTEM_PROMPT,
    HUMAN_PROMPT
)
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = AzureChatOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
)

llm_structured = llm.with_structured_output(SurgeryResponse)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system",SYSTEM_PROMPT),
        ("human",HUMAN_PROMPT)
    ]
)

chain = prompt|llm_structured

def surgery_analyzer(request : SurgeryRequest) -> SurgeryResponse:

    result = chain.invoke(
        {
           "patient_id": request.patient_id ,
           "patient_name": request.patient_name ,
            "doctor_id": request.doctor_id ,
            "doctor_name": request.doctor_name,
            "surgery_type": request.surgery_type,
            "surgery_status": request.surgery_status,
            "patient_condition": request.patient_condition,
            "surgery_comments": request.surgery_comments
        }
    )

    response = SurgeryResponse(
        **result.model_dump()
    )

    return response



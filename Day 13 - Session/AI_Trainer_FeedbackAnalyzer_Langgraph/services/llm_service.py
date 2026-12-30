from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    AZURE_OPENAI_ENDPOINT
)
from models.trainer_model import(
    TrainerFeedbackRequest,
    TrainerFeedbackResponse
)
from prompts.trainer_prompt import(
    SYSTEM_PROMPT,
    HUMAN_PROMPT
)
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI



llm = AzureChatOpenAI(
        azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION
)

llm_structured = llm.with_structured_output(TrainerFeedbackResponse)
prompt=ChatPromptTemplate.from_messages(
    [
        ("system",SYSTEM_PROMPT),
        ("human",HUMAN_PROMPT)
    ]
)

chain = prompt | llm_structured

def analyze_trainer_feedback(request: TrainerFeedbackRequest) -> TrainerFeedbackResponse:

    result = chain.invoke({
        "trainer_name" : request.trainer_name,
        "learner_name" : request.learner_name,
        "trainer_topic" : request.trainer_topic,
        "rating" : request.rating,
        "feedback" : request.feedback
    })

    response = TrainerFeedbackResponse(
        **result.model_dump()
    )
    return response


    


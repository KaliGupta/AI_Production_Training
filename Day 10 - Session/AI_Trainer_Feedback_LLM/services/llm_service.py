from config.settings import (AZURE_OPENAI_APIKEY , AZURE_OPENAI_DEPLOYMENTNAME , AZURE_OPENAI_ENDPOINT , AZURE_OPENAI_API_VERSION)
from models.ai_model import (TrainerFeedbackRequest , TrainerFeedbackResponse)
from prompts.ai_prompt import (HUMAN_PROMPT , SYSTEM_PROMPT)
from openai import AzureOpenAI


llm =   AzureOpenAI(
    api_key= AZURE_OPENAI_APIKEY,
    azure_endpoint= AZURE_OPENAI_ENDPOINT,
    azure_deployment= AZURE_OPENAI_DEPLOYMENTNAME,
    api_version= AZURE_OPENAI_API_VERSION
)


def analyze_trainer_feedback(request: TrainerFeedbackRequest) -> TrainerFeedbackResponse:

    user_prompt = HUMAN_PROMPT.format(
        trainer_name = request.trainer_name,
        learner_name = request.learner_name,
        trainer_topic = request.trainer_topic,
        trainer_rating = request.trainer_rating,
        trainer_feedback = request.trainer_feedback
    )

    response = llm.chat.completions.parse(
        model=AZURE_OPENAI_DEPLOYMENTNAME,
        messages=[
            { "role": "system",
             "content": SYSTEM_PROMPT},
            {'role': 'user',
            'content': user_prompt}
        ],

        response_format= TrainerFeedbackResponse
    )

    ai_result = response.choices[0].message.parsed

    return ai_result



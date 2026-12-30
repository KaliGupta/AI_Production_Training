from config.settings import (AZURE_OPENAI_API_VERSION,AZURE_OPENAI_APIKEY,AZURE_OPENAI_DEPLOYMENTNAME,AZURE_OPENAI_ENDPOINT)
from prompts.ai_prompts import (HUMAN_PROMPT , SYSTEM_PROMPT)
from models.ai_model import (StudentAIResponse,Student, StudentAnalysis)
from openai import AzureOpenAI
import json

llm = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_APIKEY,
    api_version=AZURE_OPENAI_API_VERSION
)

def student_analyzer_ai(request: Student) -> StudentAIResponse:

    user_prompt = HUMAN_PROMPT.format( 
        student=request.model_dump_json()
    )

    response = llm.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENTNAME,
        messages=[
            {
                "role":"system",
                "content": SYSTEM_PROMPT + "\nReturn the response in valid JSON format."
            },
            {
                "role":"user",
                "content":user_prompt
            }
        ],
        response_format={"type":"json_object"}
    )

    ai_text = response.choices[0].message.content

    ai_data = json.loads(ai_text)

    ai_analysis = StudentAnalysis(**ai_data)

    result = StudentAIResponse(
        studentId=request.studentId,
        studentName=request.studentName,
        promptingTechnique= "One-Shot Prompting",
        aIAnalysis= ai_analysis
    )

    return result



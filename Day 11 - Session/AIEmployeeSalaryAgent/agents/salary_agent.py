from langchain_openai import AzureChatOpenAI
from langchain.agents import create_agent
from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT_NAME,
    AZURE_OPENAI_ENDPOINT
)
from models.salary_model import (
    SalaryRequest,
    SalaryResponse
)
from prompts.salary_prompt import(
    SYSTEM_PROMPT
)
from tools.salary_tool import(
    calculate_basic_salary,
    calculate_hra,
    calculate_da,
    calculate_gross_salary,
    calculate_net_salary
)

def salary_create_agent():

     llm = AzureChatOpenAI(
          azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
          azure_endpoint=AZURE_OPENAI_ENDPOINT,
          api_key=AZURE_OPENAI_API_KEY,
          api_version=AZURE_OPENAI_API_VERSION
       )

     tools = [
          calculate_basic_salary,
          calculate_hra,
          calculate_da,
          calculate_gross_salary,
          calculate_net_salary
       ]

     salary_agent = create_agent(
          model=llm,
          tools=tools,
          system_prompt=SYSTEM_PROMPT,
          response_format=SalaryResponse
       )

     return salary_agent

    



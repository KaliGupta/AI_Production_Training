from langchain.agents import create_agent
from langchain_openai import AzureChatOpenAI
from config.settings import (
    AZURE_OPENAI_API_KEY , 
    AZURE_OPENAI_DEPLOYMENT_NAME , 
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_VERSION)
from models.transport_model import (
    EmployeeRequest,
    TransportResponse
)
from agents.transport_agent import (
    calculate_bus_charge,
    calculate_cab_charge,
    campus_information,
    monthly_charges
)
from prompt.transport_prompt import (
    HUMAN_PROMPT,
    SYSTEM_PROMPT
)

llm = AzureChatOpenAI(
    azure_deployment=AZURE_OPENAI_DEPLOYMENT_NAME,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION
)

tools = [
    calculate_cab_charge,
    calculate_bus_charge,
    campus_information
]

# create the langchain agent

transport_agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    response_format=TransportResponse
)



def process_employee_data(request:EmployeeRequest) -> TransportResponse:

    user_prompt = HUMAN_PROMPT.format(
    emp_id = request.emp_id,
    emp_name = request.emp_name,
    place = request.place,
    transport_type = request.transport_type
    )

    result = transport_agent.invoke({
        'messages':[
            {
                "role" : "user",
                "content" : user_prompt
            }
        ]
    })

    response = result["structured_response"]

    return response




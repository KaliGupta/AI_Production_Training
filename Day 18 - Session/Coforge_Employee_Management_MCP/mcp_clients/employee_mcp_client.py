from langchain_mcp_adapters.client import (MultiServerMCPClient)

client = MultiServerMCPClient({
    "employee_server":{
        "url": "http://127.0.0.1:8001/mcp",
        "transport":"streamable_http"
    }
})

async def get_mcp_tools():

    tools = await client.get_tools()

    return tools
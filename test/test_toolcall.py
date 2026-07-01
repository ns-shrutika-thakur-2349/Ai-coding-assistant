import asyncio

from app.llm.groq_client import GroqClient
from app.llm.prompts import SYSTEM_PROMPT
from app.mcp.client import MCPClient
from app.mcp.server_config import FILESYSTEM_SERVER
from app.mcp.tool_converter import mcp_tools_to_groq


async def main():
    mcp_client = MCPClient(FILESYSTEM_SERVER)
    await mcp_client.connect()

    tools = await mcp_client.list_tools()
    groq_tools = mcp_tools_to_groq(tools)

    llm = GroqClient()

    response = llm.chat(
        [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": "Read test.txt",
            },
        ],
        tools=groq_tools,
    )

    print(response)

    await mcp_client.disconnect()


asyncio.run(main())
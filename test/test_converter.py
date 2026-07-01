import asyncio

from app.mcp.client import MCPClient
from app.mcp.server_config import FILESYSTEM_SERVER
from app.mcp.tool_converter import mcp_tools_to_groq


async def main():

    client = MCPClient(FILESYSTEM_SERVER)

    await client.connect()

    tools = await client.list_tools()

    groq_tools = mcp_tools_to_groq(tools)

    from pprint import pprint

    pprint(groq_tools)

    await client.disconnect()


asyncio.run(main())
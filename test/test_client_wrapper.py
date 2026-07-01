import asyncio

from app.mcp.client import MCPClient
from app.mcp.server_config import FILESYSTEM_SERVER


async def main():

    client = MCPClient(FILESYSTEM_SERVER)

    await client.connect()

    tools = await client.list_tools()

    print("Available Tools")

    for tool in tools.tools:
        print(tool.name)

    result = await client.call_tool(
        "list_directory",
        {
            "path": "."
        },
    )

    print(result)

    await client.disconnect()


asyncio.run(main())
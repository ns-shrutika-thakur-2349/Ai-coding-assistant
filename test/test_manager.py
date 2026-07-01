import asyncio

from app.mcp.manager import MCPManager
from app.mcp.server_config import FILESYSTEM_SERVER, GIT_SERVER


async def main():

    manager = MCPManager()

    await manager.register_server(
        "filesystem",
        FILESYSTEM_SERVER,
    )
    await manager.register_server(
            GIT_SERVER.name,
            GIT_SERVER,
        )

    tools = await manager.get_groq_tools()

    from pprint import pprint

    pprint(tools)

    await manager.shutdown()


asyncio.run(main())
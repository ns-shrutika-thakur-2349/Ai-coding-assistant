import asyncio

from app.agent.agent import CodingAgent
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

    agent = CodingAgent(manager)

    response = await agent.chat(
        "Read test.txt"
    )

    print("\n==========================")
    print("Agent Response:")
    print("==========================")
    print(response)

    response = await agent.chat("Summarize it.")
    print(response)

    response = await agent.chat("How many words are there?")
    print(response)

    await manager.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
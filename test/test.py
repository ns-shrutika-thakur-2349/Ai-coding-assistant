import asyncio

from mcp.client.session import ClientSession
from mcp.client.stdio import (
    StdioServerParameters,
    stdio_client,
)


async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["servers/filesystem/server.py"],
    )

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            tools = await session.list_tools()

            result = await session.call_tool(
                    "list_directory",
                    {
                        "path": "."
                    }
                )

            print(result)


if __name__ == "__main__":
    asyncio.run(main())
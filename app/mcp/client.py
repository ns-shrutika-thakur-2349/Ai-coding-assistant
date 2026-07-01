from mcp.client.session import ClientSession
from mcp.client.stdio import (
    stdio_client,
    StdioServerParameters,
)

from app.mcp.server_config import MCPServerConfig


class MCPClient:

    def __init__(self, config: MCPServerConfig):
        self.config = config

        self._stdio = None
        self._session = None

        self._read_stream = None
        self._write_stream = None

    async def connect(self):
        server_params = StdioServerParameters(
            command=self.config.command,
            args=self.config.args,
        )

        self._stdio = stdio_client(server_params)

        self._read_stream, self._write_stream = await self._stdio.__aenter__()

        self._session = ClientSession(
            self._read_stream,
            self._write_stream,
        )

        await self._session.__aenter__()

        await self._session.initialize()

    async def disconnect(self):

        if self._session:
            await self._session.__aexit__(None, None, None)

        if self._stdio:
            await self._stdio.__aexit__(None, None, None)

    async def list_tools(self):
        return await self._session.list_tools()

    async def call_tool(
        self,
        tool_name: str,
        arguments: dict,
    ):
        return await self._session.call_tool(
            tool_name,
            arguments,
        )
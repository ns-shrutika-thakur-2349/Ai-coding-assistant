# class MCPManager:

#     async def connect_servers(self):
#         pass

#     async def disconnect_servers(self):
#         pass

#     async def list_tools(self):
#         pass

#     async def execute_tool(self):
#         pass
from app.mcp.client import MCPClient
from app.mcp.tool_converter import mcp_tools_to_groq


class MCPManager:
    """
    Responsible for:

    1. Managing multiple MCP server connections
    2. Discovering all available tools
    3. Routing tool execution to the correct server
    """

    def __init__(self):
        self.clients = {}

        # Maps tool name -> MCPClient
        self.tool_to_client = {}

        # Cache discovered tools
        self.tools = []

    async def register_server(self, server_name, server_config):
        """
        Register and connect a new MCP server.
        """

        client = MCPClient(server_config)

        await client.connect()

        self.clients[server_name] = client

    async def load_tools(self):
        """
        Load tools from every registered MCP server.
        """

        self.tools.clear()
        self.tool_to_client.clear()

        for client in self.clients.values():

            tool_response = await client.list_tools()

            for tool in tool_response.tools:

                self.tools.append(tool)

                self.tool_to_client[tool.name] = client

        return self.tools

    async def get_groq_tools(self):
        """
        Return all MCP tools converted into
        Groq/OpenAI function calling format.
        """

        if not self.tools:
            await self.load_tools()

        return mcp_tools_to_groq(self.tools)

    async def execute_tool(
        self,
        tool_name: str,
        arguments: dict,
    ):
        """
        Execute a tool on the correct MCP server.
        """

        if tool_name not in self.tool_to_client:
            raise ValueError(f"Unknown tool: {tool_name}")

        client = self.tool_to_client[tool_name]

        return await client.call_tool(
            tool_name,
            arguments,
        )

    async def shutdown(self):
        """
        Disconnect every registered MCP server.
        """

        for client in self.clients.values():
            await client.disconnect()

        self.clients.clear()
        self.tool_to_client.clear()
        self.tools.clear()
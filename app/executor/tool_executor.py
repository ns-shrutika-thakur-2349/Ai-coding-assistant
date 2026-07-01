from app.mcp.manager import MCPManager


class ToolExecutor:

    def __init__(self, manager: MCPManager):
        self.manager = manager

    async def execute(
        self,
        tool_name: str,
        arguments: dict,
    ):
        return await self.manager.execute_tool(
            tool_name,
            arguments,
        )
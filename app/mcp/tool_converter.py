from typing import List


def mcp_tools_to_groq(tools) -> List[dict]:
    """
    Convert MCP Tool objects into Groq/OpenAI function format.
    """

    groq_tools = []

    for tool in tools:

        groq_tools.append(
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.inputSchema,
                },
            }
        )

    return groq_tools
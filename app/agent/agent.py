import json

from app.executor.tool_executor import ToolExecutor
from app.llm.groq_client import GroqClient
from app.llm.prompts import SYSTEM_PROMPT
from app.memory.conversation import ConversationMemory


class CodingAgent:

    def __init__(self, manager):

        self.llm = GroqClient()
        self.manager = manager
        self.executor = ToolExecutor(manager)

        # Conversation memory
        self.memory = ConversationMemory(
            SYSTEM_PROMPT
        )

    async def chat(self, user_message: str):

        # Load available tools
        groq_tools = await self.manager.get_groq_tools()

        # Store user message
        self.memory.add_user(user_message)

        # -----------------------------
        # First LLM Call
        # -----------------------------

        response = self.llm.chat(
            messages=self.memory.get_messages(),
            tools=groq_tools,
        )

        # If no tool is required
        if not response.tool_calls:

            self.memory.add_assistant(
                response.content
            )

            return response.content

        # Save assistant tool call
        self.memory.messages.append(
            {
                "role": "assistant",
                "content": response.content or "",
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": tc.type,
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in response.tool_calls
                ],
            }
        )

        # -----------------------------
        # Execute tools
        # -----------------------------

        for tool_call in response.tool_calls:

            tool_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print("\n==============================")
            print(f"Calling Tool : {tool_name}")
            print(f"Arguments    : {arguments}")
            print("==============================")

            tool_result = await self.executor.execute(
                tool_name,
                arguments,
            )

            # Extract tool output
            if (
                hasattr(tool_result, "content")
                and tool_result.content
            ):
                tool_content = "\n".join(
                    item.text
                    for item in tool_result.content
                    if hasattr(item, "text")
                )
            else:
                tool_content = str(tool_result)

            # Store tool result
            self.memory.add_tool(
                tool_call.id,
                tool_content,
            )

        # -----------------------------
        # Final LLM Call
        # -----------------------------

        final_response = self.llm.chat(
            messages=self.memory.get_messages(),
        )

        # Save assistant response
        self.memory.add_assistant(
            final_response.content
        )

        return final_response.content
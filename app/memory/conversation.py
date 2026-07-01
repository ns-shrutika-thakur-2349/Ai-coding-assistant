class ConversationMemory:

    def __init__(self, system_prompt: str):

        self.messages = [
            {
                "role": "system",
                "content": system_prompt,
            }
        ]

    def add_user(self, message):

        self.messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

    def add_assistant(self, message):

        self.messages.append(
            {
                "role": "assistant",
                "content": message,
            }
        )

    def add_tool(
        self,
        tool_call_id,
        content,
    ):

        self.messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call_id,
                "content": content,
            }
        )

    def get_messages(self):
        return self.messages

    def clear(self):

        system = self.messages[0]

        self.messages = [system]
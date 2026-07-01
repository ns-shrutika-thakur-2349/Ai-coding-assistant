from groq import Groq

from app.core.config import settings
from app.llm.models import MODEL_NAME


class GroqClient:

    def __init__(self):
        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )
        self.model = MODEL_NAME

    def chat(self, messages, tools=None):

        kwargs = {
            "model": self.model,
            "messages": messages,
        }

        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = "auto"

        response = self.client.chat.completions.create(**kwargs)

        return response.choices[0].message
        
from app.llm.groq_client import GroqClient
from app.llm.prompts import SYSTEM_PROMPT

client = GroqClient()

response = client.chat(
    [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": "Who are you?"
        },
    ]
)

print(response.content)

from collections.abc import Iterator
from groq import Groq
from ..config import GROQ_API_KEY, GROQ_MODEL

class LLM:
    def __init__(self):
        if not GROQ_API_KEY:
            raise RuntimeError("GROQ_API_KEY is missing. Add it to .env and restart.")
        self.client = Groq(api_key=GROQ_API_KEY)

    def stream(self, messages: list[dict], temperature: float = 0.2) -> Iterator[str]:
        response = self.client.chat.completions.create(
            model=GROQ_MODEL, messages=messages, temperature=temperature, stream=True
        )
        for part in response:
            if not part.choices:
                continue
            token = part.choices[0].delta.content or ""
            if token:
                yield token

    def complete(self, messages: list[dict], temperature: float = 0.2) -> str:
        response = self.client.chat.completions.create(
            model=GROQ_MODEL, messages=messages, temperature=temperature, stream=False
        )
        return response.choices[0].message.content or ""

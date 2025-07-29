import os
import anthropic
from .base import BaseLLMClient

class AnthropicClient(BaseLLMClient):
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def chat(self, messages, model="claude-3-opus-20240229", **kwargs):
        system = [m["content"] for m in messages if m["role"] == "system"]
        user = "\n".join(m["content"] for m in messages if m["role"] == "user")
        response = self.client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens", 800),
            temperature=kwargs.get("temperature", 0.3),
            messages=[{"role": "user", "content": user}],
            system=system[0] if system else None
        )
        return response.content[0].text.strip()

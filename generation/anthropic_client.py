import os
import anthropic
from applied_ai.generation.generation.base import BaseLLMClient

class AnthropicClient(BaseLLMClient):
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def chat(self, messages, model="claude-3-opus-20240229", **kwargs):
        system = [m["content"] for m in messages if m["role"] == "system"]
        user = "\n".join(m["content"] for m in messages if m["role"] == "user")
        # Always set required fields, but allow kwargs to override/add
        api_args = {
            "model": model,
            "max_tokens": kwargs.pop("max_tokens", 800),
            "temperature": kwargs.pop("temperature", 0.3),
            "messages": [{"role": "user", "content": user}],
            "system": system[0] if system else None,
            **kwargs  # Forward any other params
        }
        response = self.client.messages.create(**api_args)
        return response.content[0].text.strip()
import os
import openai
from applied_ai.generation.generation.base import BaseLLMClient

class OpenAIClient(BaseLLMClient):
    def __init__(self, api_key=None):
        self.client = openai.OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))

    def chat(self, messages, model="gpt-4o", **kwargs):
        response = self.client.chat.completions.create(
            model=model,
            messages=messages,
            **kwargs
        )
        return response.choices[0].message.content.strip()

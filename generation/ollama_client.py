import os
import requests
from applied_ai.generation.generation.base import BaseLLMClient

class OllamaClient(BaseLLMClient):
    def __init__(self):
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    def chat(self, messages, model="mistral", **kwargs):
        prompt = "\n".join(f"{m['role']}: {m['content']}" for m in messages)
        resp = requests.post(f"{self.base_url}/api/generate", json={
            "model": model,
            "prompt": prompt,
            "stream": False
        })
        try:
            resp.raise_for_status()
            data = resp.json()
            print("Ollama response:", data)  # For debugging
            if "response" in data:
                return data["response"].strip()
            else:
                raise ValueError(f"Unexpected Ollama response format: {data}")
        except Exception as e:
            print("Ollama API error:", e)
            raise
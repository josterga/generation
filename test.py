from generation.router import get_llm
import os
from dotenv import load_dotenv
load_dotenv()

# Use OpenAI
llm_openai, cfg_openai = get_llm(
    provider="openai",
    model="gpt-4o-mini",
    params={"temperature": 0.7},
    api_key=os.getenv("OPENAI_API_KEY")
)
output_openai = llm_openai.chat(
    [{"role": "user", "content": "What's the capital of France?"}],
    model=cfg_openai["model"],
    **cfg_openai["params"]
)
print("OpenAI:", output_openai)

# Use Ollama
llm_ollama, cfg_ollama = get_llm(provider="ollama", model="llama2:7b")
output_ollama = llm_ollama.chat(
    [{"role": "user", "content": "What's the capital of France?"}],
    model=cfg_ollama["model"]
)
print("Ollama:", output_ollama)
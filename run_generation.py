from generation.router import get_llm
from dotenv import load_dotenv
load_dotenv()

llm, cfg = get_llm()
messages = [
    {"role": "system", "content": cfg.get("context", "You are helpful.")},
    {"role": "user", "content": "What's the capital of France?"}
]
output = llm.chat(messages, model=cfg["model"], **cfg.get("params", {}))
print("Output:", output)

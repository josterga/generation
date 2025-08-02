# `generation` — Unified LLM Generation

- **Description:**  
  Unified interface for calling LLMs (OpenAI, Anthropic, Ollama) with configurable context and parameters.
- **Entrypoint:**  
  `from generation.router import get_llm`
- **Configurable Arguments:**
  - `provider`: LLM provider (`openai`, `anthropic`, `ollama`).
  - `model`: Model name.
  - `params`: Dict of model parameters (e.g., `temperature`, `max_tokens`).
  - `context`: System prompt/context.
  - `api_key`: API key (optional, usually from env).

- **Example:**
  ```python
  from generation.router import get_llm
  llm, cfg = get_llm(provider="openai", model="gpt-4o-mini")
  messages = [
      {"role": "system", "content": cfg.get("context", "You are helpful.")},
      {"role": "user", "content": "What's the capital of France?"}
  ]
  output = llm.chat(messages, model=cfg["model"], **cfg.get("params", {}))
  ```

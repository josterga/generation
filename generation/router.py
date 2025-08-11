import yaml
import os
from applied_ai.generation.generation.openai_client import OpenAIClient
from applied_ai.generation.generation.anthropic_client import AnthropicClient
from applied_ai.generation.generation.ollama_client import OllamaClient
from applied_ai.generation.generation.utils import substitute_env_vars

def load_generation_config(path="config.yaml"):
    if not os.path.exists(path):
        return {}  # Return empty dict if config file is missing
    with open(path, "r") as f:
        raw = yaml.safe_load(f)
    return substitute_env_vars(raw.get("generation", {}))

# generation/router.py

def get_llm(provider=None, model=None, params=None, context=None, api_key=None):
    cfg = load_generation_config()
    provider = provider or cfg.get("provider")
    model = model or cfg.get("model")
    params = params or cfg.get("params", {})
    context = context or cfg.get("context", "You are helpful.")

    new_cfg = {
        "model": model,
        "params": params,
        "context": context
    }

    if provider == "openai":
        from generation.openai_client import OpenAIClient
        return OpenAIClient(api_key=api_key), new_cfg
    elif provider == "anthropic":
        from generation.anthropic_client import AnthropicClient
        return AnthropicClient(), new_cfg
    elif provider == "ollama":
        from generation.ollama_client import OllamaClient
        return OllamaClient(), new_cfg
    else:
        raise ValueError(f"Unsupported provider: {provider}")
import yaml
from .openai_client import OpenAIClient
from .anthropic_client import AnthropicClient
from .ollama_client import OllamaClient
from .utils import substitute_env_vars

def load_generation_config(path="config.yaml"):
    with open(path, "r") as f:
        raw = yaml.safe_load(f)
    return substitute_env_vars(raw.get("generation", {}))

def get_llm():
    cfg = load_generation_config()
    provider = cfg["provider"]
    if provider == "openai":
        return OpenAIClient(), cfg
    elif provider == "anthropic":
        return AnthropicClient(), cfg
    elif provider == "ollama":
        return OllamaClient(), cfg
    else:
        raise ValueError(f"Unsupported provider: {provider}")

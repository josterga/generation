import yaml
from generation.openai_client import OpenAIClient
from generation.anthropic_client import AnthropicClient
from generation.ollama_client import OllamaClient
from generation.utils import substitute_env_vars

def load_generation_config(path="config.yaml"):
    with open(path, "r") as f:
        raw = yaml.safe_load(f)
    return substitute_env_vars(raw.get("generation", {}))

# generation/router.py

def get_llm(provider=None, model=None, params=None, context=None, api_key=None):  # Add api_key here
    # Load config as fallback
    cfg = load_generation_config()
    # Override with provided arguments if given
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
        return OpenAIClient(api_key=api_key), new_cfg
    elif provider == "anthropic":
        return AnthropicClient(), new_cfg
    elif provider == "ollama":
        return OllamaClient(), new_cfg
    else:
        raise ValueError(f"Unsupported provider: {provider}")
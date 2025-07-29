class BaseLLMClient:
    def chat(self, messages: list[dict], **kwargs) -> str:
        raise NotImplementedError("chat() must be implemented by subclasses.")


from typing import Any, Literal

from core.llm import BaseChatModel
from .openai_chat import OpenAIChatModel
from .ollama_chat import OllamaChatModel

Provider = Literal["openai", "ollama"]


def create_chat_model(
        provider: Provider,
        model: str,
        **kwargs: Any
) -> BaseChatModel:
    """根据provider创建模型适配器"""
    if provider == "openai":
        return OpenAIChatModel(model=model, **kwargs)
    if provider == "ollama":
        return OllamaChatModel(model=model, **kwargs)
    raise ValueError(f"不支持的模型服务类型: {provider},当前仅支持openai和ollama,请规范输入")

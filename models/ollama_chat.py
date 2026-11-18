from collections.abc import Sequence

from ollama import Client

from core.llm import BaseChatModel, ModelError
from core.message import Message


class OllamaChatModel(BaseChatModel):
    """使用Ollama接口的模型适配器"""

    def __init__(
            self,
            model: str,
            host: str = "http://localhost:11434",
            timeout: float = 60.0
    ) -> None:
        if not model.strip():
            raise ValueError("model不能为空")
        if not host.strip():
            raise ValueError("host不能为空")
        if timeout <= 0:
            raise ValueError("timeout必须大于0")

        self.model = model
        self._client = Client(
            host=host,
            timeout=timeout
        )

    def invoke(self, messages: Sequence[Message]) -> Message:
        if not messages:
            raise ValueError("messages不能为空")

        if any(not isinstance(message, Message) for message in messages):
            raise TypeError("messages的元素必须是Message类型")

        request_messages = [
            message.to_dict() for message in messages
        ]

        try:
            response = self._client.chat(
                model=self.model,
                messages=request_messages,
                stream=False
            )
            return Message(
                role="assistant",
                content=response.message.content
            )
        except Exception as e:
            raise ModelError(f"调用Ollama模型失败: {e}") from e

    def close(self) -> None:
        self._client.close()

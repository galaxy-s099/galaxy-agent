from collections.abc import Sequence

from openai import OpenAI

from core.llm import BaseChatModel, ModelError
from core.message import Message


class OpenAIChatModel(BaseChatModel):
    """使用OpenAI接口的模型适配器"""

    def __init__(
            self,
            model: str,
            api_key: str,
            base_url: str,
            timeout: float = 60.0
    ) -> None:
        if not model.strip():
            raise ValueError("model不能为空")
        if not api_key.strip():
            raise ValueError("api_key不能为空")
        if not base_url.strip():
            raise ValueError("base_url不能为空")
        if timeout <= 0:
            raise ValueError("timeout必须大于0")

        self.model = model
        self._client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=0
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
            response = self._client.chat.completions.create(
                model=self.model,
                messages=request_messages,
                stream=False
            )

            reply = response.choices[0].message
            return Message(role="assistant", content=reply.content)
        except Exception as e:
            raise ModelError(f"调用在线模型失败: {e}") from e

    def close(self) -> None:
        self._client.close()

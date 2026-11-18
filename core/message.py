"""定义统一的消息对象"""
from dataclasses import dataclass
from typing import Literal

Role = Literal["system", "user", "assistant"]


@dataclass(frozen=True)
class Message:
    """统一的文本信息"""
    role: Role
    content: str

    def __post_init__(self) -> None:
        """检查合法性"""
        if not isinstance(self.role, str):
            raise TypeError("role必须是字符串")

        if self.role not in ("system", "user", "assistant"):
            raise ValueError("role必须是'system','user'或'assistant'")

        if not isinstance(self.content, str):
            raise TypeError("content必须是字符串")

    def to_dict(self) -> dict[str, str]:
        """消息转为字典"""
        return {
            "role": self.role,
            "content": self.content
        }

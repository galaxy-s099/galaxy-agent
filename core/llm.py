"""定义模型适配器共同遵守的调用接口"""
from abc import ABC, abstractmethod
from collections.abc import Sequence

from .message import Message


class ModelError(RuntimeError):
    """模型调用失败"""


class BaseChatModel(ABC):
    """模型的统一抽象接口"""

    @abstractmethod
    def invoke(self, messages: Sequence[Message]) -> Message:
        """根据消息历史生成回复"""
        raise NotImplementedError

    @abstractmethod
    def close(self) -> None:
        """释放模型客户端资源"""
        raise NotImplementedError
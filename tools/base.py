from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Tool:
    """封装工具的名称、描述和执行函数"""
    name: str
    description: str
    func: Callable[[str], str]

    def run(self, tool_input: str) -> str:
        """执行工具"""
        return self.func(tool_input)

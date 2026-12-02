from .base import Tool


class ToolExecutor:
    """管理工具注册、可用清单和执行"""

    def __init__(self) -> None:
        self.tools: dict[str, Tool] = {}

    def register_tool(self, tool: Tool) -> None:
        """注册工具"""
        if tool.name in self.tools:
            raise ValueError(f"工具已存在: {tool.name}")

        self.tools[tool.name] = tool

    def get_available_tools(self) -> str:
        """生成工具可用清单"""
        return "\n".join(
            f"- {tool.name}: {tool.description}"
            for tool in self.tools.values()
        )

    def execute(self, name: str, tool_input: str) -> str:
        """执行工具"""
        tool = self.tools.get(name)

        if tool is None:
            return f"错误: 未找到工具 {name}"

        try:
            return tool.run(tool_input)
        except Exception as e:
            return f"工具执行失败: {e}"

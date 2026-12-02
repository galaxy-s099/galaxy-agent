import re

from core.llm import BaseChatModel
from core.message import Message
from prompts.react import REACT_PROMPT_TEMPLATE
from tools.tool_executor import ToolExecutor


class ReActAgent:
    def __init__(
            self,
            model: BaseChatModel,
            tool_executor: ToolExecutor,
            max_steps: int = 5
    ) -> None:
        if max_steps <= 0:
            raise ValueError("max_steps必须大于0")

        self.model = model
        self.tool_executor = tool_executor
        self.max_steps = max_steps

    def run(self, question: str) -> str:
        if not question.strip():
            raise ValueError("question不能为空")

        history: list[str] = []

        for step in range(1, self.max_steps + 1):
            prompt = REACT_PROMPT_TEMPLATE.format(
                tools=self.tool_executor.get_available_tools(),
                question=question,
                history="\n".join(history) or "暂无执行记录"
            )

            response = self.model.invoke([Message(role="user", content=prompt)])
            text = response.content.strip()

            print(f"\n--- 第{step}步 ---")
            print(text)

            match = re.search(
                r"^Action:[ \t]*(\w+)\[(.*)\]\Z",
                text,
                re.MULTILINE | re.DOTALL
            )

            if match is None:
                history.append(
                    f"{text}\n"
                    "Observation: 格式错误，请输出 "
                    "Action: 工具名[输入] 或 Action: Finish[答案]。"
                )
                continue

            name, tool_input = match.groups()

            if name == "Finish":
                return tool_input

            observation = self.tool_executor.execute(name, tool_input)
            print(f"Observation:{observation}")

            history.append(
                f"Action: {name}[{tool_input}]\n"
                f"Observation: {observation}"
            )

        raise RuntimeError("已达到最大执行步数，任务尚未完成")

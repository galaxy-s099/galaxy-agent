import json

from core.llm import BaseChatModel
from core.message import Message
from prompts.planner import PLANNER_PROMPT_TEMPLATE


class Planner:
    """生成计划"""

    def __init__(self, model: BaseChatModel) -> None:
        self.model = model

    def plan(self, question: str, tools: str = "") -> list[str]:
        if not question.strip():
            raise ValueError("question不能为空")

        prompt = PLANNER_PROMPT_TEMPLATE.format(
            question=question,
            tools=tools or "暂无可用工具"
        )

        response = self.model.invoke([Message(role="user", content=prompt)])

        try:
            steps = json.loads(response.content)
        except json.JSONDecodeError as e:
            raise ValueError("模型返回的计划不是合法JSON") from e

        if not 1 <= len(steps) <= 5:
            raise ValueError("模型返回的计划步骤不在1到5之间")

        return steps

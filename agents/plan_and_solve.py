from agents.executor import Executor
from agents.planner import Planner
from agents.react import ReActAgent
from core.llm import BaseChatModel
from tools.tool_executor import ToolExecutor


class PlanAndSolveAgent:
    """先生成计划，再按步骤执行"""

    def __init__(
            self,
            model: BaseChatModel,
            tool_executor: ToolExecutor,
            max_steps: int = 5
    ) -> None:
        self.tool_executor = tool_executor
        self.planner = Planner(model)
        react_agent = ReActAgent(
            model=model,
            tool_executor=tool_executor,
            max_steps=max_steps
        )
        self.executor = Executor(react_agent)

    def run(self, question: str) -> str:
        print("\n=== 生成任务计划 ===")
        plan = self.planner.plan(
            question=question,
            tools=self.tool_executor.get_available_tools()
        )

        for index, step in enumerate(plan, start=1):
            print(f"{index}. {step}")

        print("\n=== 按计划执行 ===")

        return self.executor.execute(
            question=question,
            plan=plan
        )

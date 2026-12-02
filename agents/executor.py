from agents.react import ReActAgent
from prompts.executor import EXECUTOR_PROMPT_TEMPLATE


class Executor:
    """按计划执行，逐步调用ReAct"""

    def __init__(self, react_agent: ReActAgent) -> None:
        self.react_agent = react_agent

    def execute(self, question: str, plan: list[str]) -> str:
        if not plan:
            raise ValueError("plan不能为空")

        plan_text = "\n".join(
            f"{index}. {step}"
            for index, step in enumerate(plan, start=1)
        )

        history: list[str] = []
        final_answer = ""

        for index, step in enumerate(plan, start=1):
            print(f"\n=== 执行计划步骤 {index}/{len(plan)}：{step} ===")

            prompt = EXECUTOR_PROMPT_TEMPLATE.format(
                question=question,
                plan=plan_text,
                history="\n\n".join(history) or "暂无执行结果",
                current_step=step
            )

            final_answer = self.react_agent.run(prompt)

            history.append(
                f"步骤{index}：{step}\n"
                f"结果：{final_answer}"
            )

            print(f"步骤结果：{final_answer}")

        return final_answer

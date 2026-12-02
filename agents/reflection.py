from core.llm import BaseChatModel
from core.message import Message
from prompts.reflection import INITIAL_PROMPT_TEMPLATE, REFLECT_PROMPT_TEMPLATE, REFINE_PROMPT_TEMPLATE


class ReflectionAgent:
    """生成初稿并进行评审与修改"""

    def __init__(
            self,
            model: BaseChatModel,
            max_iterations: int = 3,
    ) -> None:
        if max_iterations <= 0:
            raise ValueError("max_iterations必须大于0")

        self.model = model
        self.max_iterations = max_iterations

    def run(self, task: str) -> str:
        if not task.strip():
            raise ValueError("task不能为空")

        answer = self._invoke(INITIAL_PROMPT_TEMPLATE.format(task=task))
        print(f"\n=== 初稿 ===\n{answer}")

        for iteration in range(1, self.max_iterations + 1):
            feedback = self._invoke(REFLECT_PROMPT_TEMPLATE.format(task=task, answer=answer))
            print(f"\n=== 第{iteration}轮评审 ===\n{feedback}")
            status = feedback.split("\n", 1)[0].strip()

            if status == "PASS":
                print("\n评审通过")
                return answer

            if status != "REVISE":
                raise ValueError("评审第一行必须是PASS或REVISE")

            if iteration == self.max_iterations:
                break

            answer = self._invoke(REFINE_PROMPT_TEMPLATE.format(task=task, answer=answer, feedback=feedback))
            print(f"\n=== 修改后的回答 ===\n{answer}")

        print("\n已达到最大评审轮数，改进停止")
        return answer

    def _invoke(self, prompt: str) -> str:
        response = self.model.invoke([Message(role="user", content=prompt)])
        return response.content.strip()

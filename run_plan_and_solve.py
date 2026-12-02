from agents.plan_and_solve import PlanAndSolveAgent
from config import load_model_config
from models.factory import create_chat_model
from tools.base import Tool
from tools.tool_executor import ToolExecutor


def count_chars(text: str) -> str:
    """统计输入文本的字符数量"""
    return str(len(text))


def main() -> None:
    config = load_model_config()
    executor = ToolExecutor()
    executor.register_tool(
        Tool(
            name="TextLength",
            description="统计输入文本的字符数量，输入需要统计的原始文本。",
            func=count_chars
        )
    )
    model = create_chat_model(**config)

    try:
        agent = PlanAndSolveAgent(
            model=model,
            tool_executor=executor,
            max_steps=5
        )
        print(f"供应商：{config['provider']}，模型：{config['model']}")
        question = input("请输入您的问题：").strip()
        while not question:
            question = input("问题不能为空，请重新输入：").strip()

        answer = agent.run(question)
        print(f"\n最终答案：{answer}")

    finally:
        model.close()


if __name__ == "__main__":
    main()

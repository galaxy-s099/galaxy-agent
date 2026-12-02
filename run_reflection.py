from agents.reflection import ReflectionAgent
from config import load_model_config
from models.factory import create_chat_model


def main() -> None:
    config = load_model_config()
    model = create_chat_model(**config)
    try:
        agent = ReflectionAgent(model=model, max_iterations=3)
        print(f"供应商：{config['provider']}，模型：{config['model']}")
        task = input("请输入任务：").strip()
        while not task:
            task = input("任务不能为空，请重新输入：").strip()

        answer = agent.run(task)
        print(f"\n最终返回的回答：\n{answer}")

    finally:
        model.close()


if __name__ == "__main__":
    main()

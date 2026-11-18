from config import load_model_config
from core.message import Message
from models.factory import create_chat_model


def main() -> None:
    config = load_model_config()
    model = create_chat_model(**config)

    try:
        print(f"供应商：{config['provider']}，模型：{config['model']}")

        question = input("请输入您的问题：").strip()
        while not question:
            question = input("问题不能为空，请重新输入:").strip()

        messages = [
            Message(
                role="system",
                content="你是一个乐于助人的助手，请使用中文回答。"
            ),
            Message(role="user", content=question)
        ]

        response = model.invoke(messages)
        print(response.content)

    finally:
        model.close()


if __name__ == "__main__":
    main()

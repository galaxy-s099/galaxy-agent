import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv


def load_model_config() -> dict[str, Any]:
    """读取项目根目录的.env和环境变量"""
    env_path = Path(__file__).with_name(".env")
    load_dotenv(env_path)

    provider = os.getenv("MODEL_PROVIDER")

    config = {
        "provider": provider,
        "model": os.getenv("MODEL_NAME"),
        "timeout": float(os.getenv("MODEL_TIMEOUT", 60))
    }

    if provider == "openai":
        config.update(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL")
        )

    elif provider == "ollama":
        config.update(
            host=os.getenv("OLLAMA_HOST", "http://localhost:11434")
        )

    else:
        raise ValueError(f"不支持的模型服务类型: {provider}")

    return config

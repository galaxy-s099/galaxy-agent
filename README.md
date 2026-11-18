# Galaxy Agent

通过逐文件编写、审核和运行代码，学习并构建自己的 Python Agent 框架。

## v0.1 基础闭环

- 统一的文本消息对象 `Message`。
- 统一的模型接口 `BaseChatModel`，包含 `invoke()` 和 `close()`。
- OpenAI 兼容 Chat Completions 接口与 Ollama 原生接口适配器。
- 根据 `provider` 选择适配器的工厂函数。
- 从 `.env` 和环境变量读取配置。
- 单轮命令行对话入口。

当前流程：读取配置 → 创建模型 → 构造消息 → 调用模型 → 打印回答 → 释放连接。

## 安装与运行

开发环境为 Python 3.14.10。以下命令使用 PowerShell，在项目根目录执行：

```powershell
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

编辑 `.env`，填写模型配置。使用 Ollama 时，先启动本地 Ollama 服务，并将 `MODEL_NAME` 设置为 `ollama list` 中已有的完整模型名称：

```dotenv
MODEL_PROVIDER=ollama
MODEL_NAME=replace-with-your-model-name
MODEL_TIMEOUT=120
OLLAMA_HOST=http://localhost:11434
```

使用 OpenAI 兼容服务时，配置如下：

```dotenv
MODEL_PROVIDER=openai
MODEL_NAME=replace-with-your-model-name
MODEL_TIMEOUT=60
OPENAI_API_KEY=replace-with-your-api-key
OPENAI_BASE_URL=replace-with-your-api-base-url
```

`OPENAI_BASE_URL` 应填写服务提供的兼容 API 根地址，不包含 `/chat/completions`。已有系统环境变量优先于 `.env`。本地 `.env` 已通过 `.gitignore` 排除。

运行程序并输入问题：

```powershell
& .\.venv\Scripts\python.exe run.py
```

也可以在 PyCharm 中选择 `.venv\Scripts\python.exe` 作为项目解释器，然后运行 `run.py`。

## 目录结构

```text
galaxy-agent/
├── core/
│   ├── message.py          # 统一消息
│   └── llm.py              # 模型接口与异常
├── models/
│   ├── openai_chat.py      # OpenAI 兼容适配器
│   ├── ollama_chat.py      # Ollama 原生适配器
│   └── factory.py          # 模型工厂
├── config.py               # 配置加载
├── run.py                  # 单轮对话入口
├── .env.example            # 配置模板
└── requirements.txt        # 运行依赖
```

## 后续迭代

逐步实现工具与 ReAct、Plan-and-Solve、Reflection，再扩展状态管理、记忆与检索、上下文工程、智能体通信协议和综合实例。v0.1 以同步文本调用为基础，优先保持实现简洁。

# Galaxy Agent

通过逐文件编写、审核和运行代码，学习并构建自己的 Python Agent 框架。

## v0.2 三种基础范式

在 v0.1 模型调用闭环的基础上，加入工具封装、工具执行器和三种基础范式：

- **ReAct**：调用模型 → 解析文本 Action → 执行工具 → 回填 Observation → 继续行动或 Finish。
- **Plan-and-Solve**：Planner 生成计划 → Executor 将步骤交给 ReAct → 传递已完成结果 → 返回最后一步的汇总答案。
- **Reflection**：生成初稿 → 模型评审 → 按反馈修改 → 再次评审，直到 PASS 或达到轮数上限。

三个范式共用模型接口和配置。ReAct 与 Plan-and-Solve 的示例注册了 `TextLength` 工具，字符统计包含空格。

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

## 运行 v0.2 示例

完成上述环境和模型配置后，在项目根目录运行对应入口：

```powershell
& .\.venv\Scripts\python.exe run_react.py
& .\.venv\Scripts\python.exe run_plan_and_solve.py
& .\.venv\Scripts\python.exe run_reflection.py
```

每个入口独立运行，按提示输入问题或任务。可使用以下问题检查 ReAct 和 Plan-and-Solve：

```text
请分别使用 TextLength 工具统计 hello 和 i love you 的字符数量，比较哪个更长，并计算两者的差值。
```

预期工具结果分别为 5 和 10，最终回答后者多 5 个字符。Plan-and-Solve 会先打印计划，再按步骤执行。

Reflection 示例任务：

```text
请编写一个Python函数，返回整数列表中第二大的不同整数；不足两个不同整数时返回None。请给出包含重复值、负数和空列表的使用示例。
```

观察初稿、PASS 或 REVISE 评审，以及需要时产生的修改稿。初稿可以直接通过评审。默认 `max_iterations=3` 表示最多 3 次评审、2 次修改；达到上限会返回当前稿，不表示评审通过。

## 当前实现范围

- ReAct 使用文本动作协议，每轮约定一个 Action，工具接收和返回字符串；尚未接入原生结构化工具调用。
- Planner 要求模型返回 JSON 步骤数组，当前实现进行 JSON 解析和长度检查；数组及元素的完整类型校验、格式修复和重新规划留待后续迭代。
- Reflection 的 PASS 是模型给出的评审结论；示例不会实际执行生成的 Python 代码或运行其测试。
- 执行历史保存在单次运行的局部变量中，后续再加入持久化、记忆与检索、上下文管理等能力。

## 目录结构

```text
galaxy-agent/
├── agents/
│   ├── react.py            # ReAct 循环
│   ├── planner.py          # 计划生成
│   ├── executor.py         # 逐步执行与结果传递
│   ├── plan_and_solve.py   # 规划与执行的组合
│   └── reflection.py       # 评审与修改循环
├── core/
│   ├── message.py          # 统一消息
│   └── llm.py              # 模型接口与异常
├── models/
│   ├── openai_chat.py      # OpenAI 兼容适配器
│   ├── ollama_chat.py      # Ollama 原生适配器
│   └── factory.py          # 模型工厂
├── prompts/
│   ├── react.py            # ReAct 文本协议
│   ├── planner.py          # 规划提示词
│   ├── executor.py         # 步骤执行上下文
│   └── reflection.py       # 生成、评审和修改提示词
├── tools/
│   ├── base.py             # 工具对象
│   └── tool_executor.py    # 工具注册与执行
├── config.py               # 配置加载
├── run.py                  # 单轮对话入口
├── run_react.py            # ReAct 示例入口
├── run_plan_and_solve.py   # Plan-and-Solve 示例入口
├── run_reflection.py       # Reflection 示例入口
├── .env.example            # 配置模板
└── requirements.txt        # 运行依赖
```

## 后续迭代

在三种基础范式之上，逐步扩展状态管理、记忆与检索、上下文工程、智能体通信协议和综合实例。当前版本以同步文本调用为基础，优先保持实现简洁。

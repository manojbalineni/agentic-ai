# 🤖 Agentic AI Learning Journey

This repository documents a hands-on learning journey through Agentic AI, from Python fundamentals and Pydantic validation to model calls, structured responses, and tool-using agents.

The lessons are organized by week, with each topic kept as a separate Python project containing notebooks or source code.

## 🗺️ Learning Roadmap

| Week | Topic | Status | Folder |
| --- | --- | --- | --- |
| 1 | Python Refresher | ✅ Completed | [`week-1/1_python-refresher`](./week-1/1_python-refresher) |
| 1 | Pydantic | ✅ Completed | [`week-1/2_pydantic`](./week-1/2_pydantic) |
| 2 | Python Agents | ✅ Completed | [`week-2/1_python_agents`](./week-2/1_python_agents) |
| 2 | Agent Project | ✅ Completed | [`week-2/project`](./week-2/project) |
| 3 | LangChain Basics | ✅ Completed | [`week-3/lang-chain-basics`](./week-3/lang-chain-basics) |
| 4 | LangChain Course | 🚧 In Progress | [`week-4/langchain-course`](./week-4/langchain-course) |

**Legend:** ✅ Completed · 🚧 In Progress · ⏳ Planned

## 📂 Repository Structure

```text
agentic-ai/
├── week-1/
│   ├── 1_python-refresher/
│   │   ├── src/python_refresher/
│   │   │   └── *.ipynb
│   │   ├── pyproject.toml
│   │   └── README.md
│   └── 2_pydantic/
│       ├── src/pydantic/
│       │   ├── *.ipynb
│       │   └── account.json
│       ├── pyproject.toml
│       └── README.md
├── week-2/
│   ├── 1_python_agents/
│   │   ├── src/_1_python_agents/
│   │   │   ├── 1_ai_model_chatbot_agent.py
│   │   │   ├── 2_callling_open_ai.py
│   │   │   ├── 3_calling_anthropic_api.py
│   │   │   ├── 4_calling_groq_api.py
│   │   │   ├── 5_calling_open_router.py
│   │   │   ├── 6_calling_ai_models.py
│   │   │   ├── 7_structuring_with_pydantic.py
│   │   │   ├── 8_giving_it_tool.py
│   │   │   └── 9_ai_to_choose_tool.py
│   │   ├── pyproject.toml
│   │   ├── uv.lock
│   │   └── README.md
│   └── project/
│       ├── src/project/
│       │   └── streamlit_app.py
│       ├── pyproject.toml
│       ├── uv.lock
│       └── README.md
├── week-3/
│   └── lang-chain-basics/
│       ├── src/lang_chain_basics/
│       │   └── 1_lang_chain_basics.py
│       ├── pyproject.toml
│       ├── uv.lock
│       └── README.md
├── week-4/
│   ├── Reference Materials/
│   │   ├── 1_Langchain_Introduction.ipynb
│   │   ├── 2_environment_models_messages.ipynb
│   │   └── 3_prompt_templates_structured_output.ipynb
│   └── langchain-course/
│       ├── src/langchain_course/
│       │   ├── Commands/
│       │   │   └── commands.txt
│       │   └── Jupyter Notebooks/
│       │       ├── 1_set_up.ipynb
│       │       ├── 2_models_in_langchain.ipynb
│       │       └── 3_messages_langchain.ipynb
│       ├── pyproject.toml
│       └── README.md
└── README.md
```

## 📝 Topics

### 📘 Week 1

#### 🐍 Python Refresher

An introduction to Python concepts used in AI development:

- Python basics and data structures
- Object-oriented programming
- Error handling
- Decorators

Notebooks are available in [`week-1/1_python-refresher/src/python_refresher`](./week-1/1_python-refresher/src/python_refresher).

#### 🧩 Pydantic

A practical introduction to data validation and settings management using Python type hints:

- Pydantic basics
- Structured data models
- Validation and serialization

Notebooks are available in [`week-1/2_pydantic/src/pydantic`](./week-1/2_pydantic/src/pydantic).

### 📗 Week 2

#### 🧠 Python Agents

The Python Agents project progresses through increasingly capable AI patterns:

- **AI model:** sends a prompt and receives a one-shot prediction
- **Chatbot:** adds conversational history
- **Agent:** uses history, structured extraction, and tools
- **Provider integrations:** calls OpenAI, Anthropic, Groq, and OpenRouter
- **Structured output:** validates model replies with Pydantic
- **Tool calling:** lets the model choose and invoke Python functions

Key examples are in [`week-2/1_python_agents/src/_1_python_agents`](./week-2/1_python_agents/src/_1_python_agents):

| File | Purpose |
| --- | --- |
| `1_ai_model_chatbot_agent.py` | Compares model, chatbot, and agent patterns |
| `2_callling_open_ai.py` | Calls OpenAI directly |
| `3_calling_anthropic_api.py` | Calls Anthropic's Claude API |
| `4_calling_groq_api.py` | Calls a model through Groq |
| `5_calling_open_router.py` | Calls an automatically selected free model through OpenRouter |
| `6_calling_ai_models.py` | Demonstrates provider selection and unified model access |
| `7_structuring_with_pydantic.py` | Extracts and validates structured data from model output |
| `8_giving_it_tool.py` | Manually extracts fields and calls a weather tool |
| `9_ai_to_choose_tool.py` | Gives the model tool schemas and executes its tool choices |

#### 🚀 Agent Project

**Project Zero Agent** — a Streamlit chat app that wraps a framework-free, tool-calling agent in a web UI.

- **Agent loop:** choose → execute → observe → repeat, until the model gives a final answer or `max_turns` is reached
- **Chat memory:** conversation history is kept in `st.session_state` so it survives Streamlit re-runs
- **Model:** `gpt-4o-mini` via an OpenAI-compatible client (Groq and OpenRouter options are included but commented out)

The agent can choose between three tools:

| Tool | Purpose |
| --- | --- |
| `get_weather` | Returns sample weather data for Tokyo, Delhi, and London |
| `calculator` | Safely evaluates arithmetic expressions (only digits, operators, and parentheses are allowed) |
| `convert_currency` | Converts currencies using live rates from the free Frankfurter API |

The app is in [`week-2/project/src/project/streamlit_app.py`](./week-2/project/src/project/streamlit_app.py).

### 📙 Week 3

#### 🔗 LangChain Basics

Learning how to build LLM applications and agents with the LangChain framework, using `langchain`, `langchain-openai`, and `langchain-anthropic`.

| File | Purpose |
| --- | --- |
| `1_lang_chain_basics.py` | Builds a first agent with `create_agent`, gives it a `get_weather` tool, and invokes it with a user message |

The first lesson shows how LangChain replaces the hand-written agent loop from Week 2: the model is selected with a provider-prefixed string (`openai:...`), plain Python functions with docstrings become tools, and `agent.invoke(...)` returns the full message history, with the final answer in the last message.

### 📕 Week 4

#### 🦜 LangChain Course

A deeper course on the LangChain ecosystem. The project uses `langchain`, `langchain-openai`, `langchain-openrouter`, `langchain-community`, and `langgraph`. It also installs `langchain-mcp-adapters`, `langchain-chroma`, `chromadb`, and `pypdf` for the MCP and retrieval (RAG) lessons ahead.

Lesson notebooks are in [`week-4/langchain-course/src/langchain_course/Jupyter Notebooks`](./week-4/langchain-course/src/langchain_course/Jupyter%20Notebooks):

| Notebook | Purpose |
| --- | --- |
| `1_set_up.ipynb` | Loads API keys from `.env` and checks the setup by building and invoking a first agent with `create_agent` |
| `2_models_in_langchain.ipynb` | Uses `init_chat_model` to create chat models from a model name or a provider-prefixed string (`openai:...`), sends `SystemMessage`/`HumanMessage` lists, inspects the `AIMessage` response, and calls models through OpenRouter (`auto`, a specific model, and the free `openrouter/free` router). It then covers model parameters (`temperature`, `timeout`, `max_tokens`, `max_retries`), invocation with role dicts or message objects, streaming with `stream()` and combining `AIMessageChunk`s, `batch()` and `batch_as_completed()`, binding tools with `bind_tools()` and reading `tool_calls`, and structured output with `with_structured_output()` and a Pydantic model |
| `3_messages_langchain.ipynb` | Works with LangChain message types: a single string vs. a message list vs. role dicts, `SystemMessage` to set behaviour, `HumanMessage` (text and multimodal content), `AIMessage` with `usage_metadata` and `tool_calls`, and `ToolMessage`. It runs a manual tool loop: the model requests `get_weather`, the notebook calls it, then sends the result back as a `ToolMessage` to get the final answer |

The `uv` commands used to create the project and add its dependencies are listed in [`Commands/commands.txt`](./week-4/langchain-course/src/langchain_course/Commands/commands.txt).

Reference notes are in [`week-4/Reference Materials`](./week-4/Reference%20Materials):

| Notebook | Purpose |
| --- | --- |
| `1_Langchain_Introduction.ipynb` | Introduces the LangChain ecosystem: what LangGraph, LangChain, Deep Agents, and LangSmith each do, the three tiers they form, and a timeline of how the framework has changed |
| `2_environment_models_messages.ipynb` | Covers environment setup (packages, `.env` API keys, a quickstart check) and the standard model interface: System/Human/AI/Tool messages, the full `AIMessage` object, token usage metadata, streaming `AIMessageChunk`s, and tool call requests |
| `3_prompt_templates_structured_output.ipynb` | Builds reusable `ChatPromptTemplate`s piped into models with `\|`, then forces structured output with `with_structured_output()`, comparing Pydantic `BaseModel` vs. `TypedDict` and `ToolStrategy` vs. `ProviderStrategy`, ending with a template-to-structured-output pipeline |

The project is in [`week-4/langchain-course`](./week-4/langchain-course).

## 🛠️ Technology

- Python 3.12+
- Pydantic
- Jupyter notebooks
- `python-dotenv`
- OpenAI-compatible provider APIs
- Anthropic API
- Groq API
- OpenRouter API
- Streamlit
- LangChain (`langchain`, `langchain-openai`, `langchain-anthropic`, `langchain-openrouter`, `langchain-community`)
- LangGraph
- Chroma (`chromadb`, `langchain-chroma`) and `pypdf`
- MCP adapters (`langchain-mcp-adapters`)
- Frankfurter currency API
- `uv` for project and environment management

## 🔑 Environment Setup

Create a `.env` file inside `week-2/1_python_agents` and add one or more provider keys:

```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GROQ_API_KEY=your_groq_key
OPENROUTER_API_KEY=your_openrouter_key
```

For the Agent Project, create a `.env` file inside `week-2/project` with `OPENAI_API_KEY` set.

For LangChain Basics, create a `.env` file inside `week-3/lang-chain-basics` with `OPENAI_API_KEY` set (add `ANTHROPIC_API_KEY` to try Anthropic models).

For the LangChain Course, create a `.env` file inside `week-4/langchain-course` with `OPENAI_API_KEY` and `OPENROUTER_API_KEY` set.

The provider demos select an available key at runtime. Groq and OpenRouter provide OpenAI-compatible integrations, while Anthropic uses the Anthropic SDK.

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/manojbalineni/agentic-ai.git
cd agentic-ai
```

Enter a topic project and use `uv` to run it. For example:

```bash
cd week-2/1_python_agents
uv sync
uv run python src/_1_python_agents/1_ai_model_chatbot_agent.py
uv run python src/_1_python_agents/9_ai_to_choose_tool.py
```

Provider-specific examples can be run individually:

```bash
uv run python src/_1_python_agents/2_callling_open_ai.py
uv run python src/_1_python_agents/3_calling_anthropic_api.py
uv run python src/_1_python_agents/4_calling_groq_api.py
uv run python src/_1_python_agents/5_calling_open_router.py
```

Run the Agent Project's Streamlit app:

```bash
cd week-2/project
uv sync
uv run streamlit run src/project/streamlit_app.py
```

Run the LangChain Basics agent:

```bash
cd week-3/lang-chain-basics
uv sync
uv run python src/lang_chain_basics/1_lang_chain_basics.py
```

Open the notebooks in VS Code or Jupyter:

```bash
code week-1/1_python-refresher
code week-1/2_pydantic
code "week-4/Reference Materials"
code week-4/langchain-course
```

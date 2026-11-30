# 🤖 Agentic AI Learning Journey

This repository documents a hands-on learning journey through Agentic AI, from Python fundamentals and Pydantic validation to model calls, structured responses, and tool-using agents.

The lessons are organized by week, with each topic kept as a separate Python project containing notebooks or source code.

## 🗺️ Learning Roadmap

| Week | Topic | Status | Folder |
| --- | --- | --- | --- |
| 1 | Python Refresher | ✅ Completed | [`week-1/1_python-refresher`](./week-1/1_python-refresher) |
| 1 | Pydantic | ✅ Completed | [`week-1/2_pydantic`](./week-1/2_pydantic) |
| 2 | Python Agents | 🚧 In Progress | [`week-2/1_python_agents`](./week-2/1_python_agents) |
| 2 | Agent Project | ⏳ Planned | [`week-2/project`](./week-2/project) |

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

A starter project layout for upcoming hands-on Agentic AI implementations.

## 🛠️ Technology

- Python 3.12+
- Pydantic
- Jupyter notebooks
- `python-dotenv`
- OpenAI-compatible provider APIs
- Anthropic API
- Groq API
- OpenRouter API
- `uv` for project and environment management

## 🔑 Environment Setup

Create a `.env` file inside `week-2/1_python_agents` and add one or more provider keys:

```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GROQ_API_KEY=your_groq_key
OPENROUTER_API_KEY=your_openrouter_key
```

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

Open the notebooks in VS Code or Jupyter:

```bash
code week-1/1_python-refresher
code week-1/2_pydantic
```

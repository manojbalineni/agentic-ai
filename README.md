# 🤖 Agentic AI Learning Journey

This repository documents my learning journey through Agentic AI, covering Python fundamentals, data validation with Pydantic, and the progression from AI models to chatbots and agents.

The topics are organized by week, with each topic kept as a separate Python project containing notebooks or source code.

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
│   │   │   └── 1_ai_model_chatbot_agent.py
│   │   ├── pyproject.toml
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

An introduction to the Python concepts used in AI development:

- Python basics
- Data structures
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

A structural comparison of three AI patterns:

- **AI model:** performs a one-shot prediction without memory
- **Chatbot:** adds conversational history
- **Agent:** adds history and tool selection

The example implementation is in [`1_ai_model_chatbot_agent.py`](./week-2/1_python_agents/src/_1_python_agents/1_ai_model_chatbot_agent.py).

#### 🚀 Agent Project

A starter project layout for upcoming hands-on Agentic AI implementations.

## 🛠️ Technology

- Python 3.12+
- Pydantic
- Jupyter notebooks
- `uv` for project and environment management

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/manojbalineni/agentic-ai.git
cd agentic-ai
```

Enter a topic project and use `uv` to run it. For example:

```bash
cd week-2/1_python_agents
uv run python src/_1_python_agents/1_ai_model_chatbot_agent.py
```

You can also open the notebooks in VS Code or Jupyter:

```bash
code week-1/1_python-refresher
code week-1/2_pydantic
```

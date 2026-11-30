"""Letting the model choose a tool for itself, via a tool schema.

Needs an OpenAI-compatible provider (Groq, OpenRouter, or OpenAI) --
Anthropic's tool-calling API uses a different response shape, covered
in a later module.

"""

import json
import os

from dotenv import load_dotenv

load_dotenv()


SAMPLE_WEATHER = {
    "tokyo": {"celsius": 22, "conditions": "partly cloudy"},
    "delhi": {"celsius": 34, "conditions": "clear skies"},
    "london": {"celsius": 15, "conditions": "light rain"},
}

SAMPLE_CAPITALS = {
    "japan": "Tokyo",
    "india": "New Delhi",
    "france": "Paris",
    "united kingdom": "London",
}


# ---------------------------------------------------------------------------
# The actual tools -- plain Python functions, unaware that an AI exists.
# ---------------------------------------------------------------------------

def get_weather(city: str) -> str:
    """Same tool as File 4 -- a plain function, unaware that an AI exists."""
    data = SAMPLE_WEATHER.get(city.lower())
    if data is None:
        return f"No weather data for {city!r}."
    return f"{city.title()}: {data['celsius']}C, {data['conditions']}"


def get_capital(country: str) -> str:
    capital = SAMPLE_CAPITALS.get(country.lower())
    if capital is None:
        return f"No capital data for {country!r}."
    return f"The capital of {country.title()} is {capital}."


# ---------------------------------------------------------------------------
# Schemas -- the "menu" handed to the model. It never sees the functions
# themselves, only these descriptions. The wording of "description" is what
# tells the model when each tool is relevant to a given question.
# ---------------------------------------------------------------------------

get_weather_schema = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a city. Use this whenever "
                       "the user asks about weather, temperature, or conditions "
                       "in a specific place. Don't use it for AQI.",
        # FIX: "parameters" must live INSIDE "function". Previously a stray "}"
        # closed "function" early, so the model saw get_weather with no args.
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "The city name, e.g. 'Tokyo'."}
            },
            "required": ["city"],
        },
    },
}

get_air_quality_schema = {
    "type": "function",
    "function": {
        "name": "get_air_quality",
        "description": "Get the current air quality for a city. Use this whenever "
                       "the user asks about air quality, pollution, or AQI "
                       "in a specific place.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "The city name, e.g. 'Delhi'."}
            },
            "required": ["city"],
        },
    },
}

get_calculator_schema = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Use this tool to perform calculations. Use this whenever "
                       "the user asks for a calculation or a math problem.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {"type": "string", "description": "The mathematical expression to calculate, e.g. '2 + 2'."}
            },
            "required": ["expression"],
        },
    },
}

get_capital_schema = {
    "type": "function",
    "function": {
        "name": "get_capital",
        "description": "Get the capital city of a country. Use this whenever "
                       "the user asks about the capital of a specific country.",
        "parameters": {
            "type": "object",
            "properties": {
                "country": {"type": "string", "description": "The country name, e.g. 'France'."}
            },
            "required": ["country"],
        },
    },
}

get_tool_schema_for_llm_schema = {
    "type": "function",
    "function": {
        "name": "get_tool_schema_for_llm",
        "description": "Get the schema of a tool by its name. Use this whenever "
                       "the user asks for the schema of a specific tool.",
        "parameters": {
            "type": "object",
            "properties": {
                "tool_name": {"type": "string", "description": "The name of the tool, e.g. 'get_weather'."}
            },
            "required": ["tool_name"],
        },
    },
}


def get_tool_schemas() -> dict:
    return {
        "get_weather": get_weather_schema,
        "get_air_quality": get_air_quality_schema,
        "calculator": get_calculator_schema,
        "get_capital": get_capital_schema,
    }


def get_tool_schema_for_llm(tool_name: str) -> str:
    """Tool the model can call to look up another tool's schema."""
    schema = get_tool_schemas().get(tool_name)
    if schema is None:
        return f"No tool named {tool_name!r}."
    return json.dumps(schema)


# Name the model chooses -> the real Python function to run.
AVAILABLE_TOOLS = {
    "get_weather": get_weather,
    "get_capital": get_capital,
    "get_tool_schema_for_llm": get_tool_schema_for_llm,
}

# The schemas we actually offer the model on each call.
TOOLS_FOR_MODEL = [
    get_weather_schema,
    get_capital_schema,
    get_tool_schema_for_llm_schema,
]


# ---------------------------------------------------------------------------
# Provider setup
# ---------------------------------------------------------------------------

def get_client_and_model():
    """Picks whichever OpenAI-compatible provider has a key set. Raises
    clearly if none is configured, since real decision-making genuinely
    needs a real model to call.
    """
    from openai import OpenAI

    if os.environ.get("GROQ_API_KEY"):
        print("Using Groq API...")
        return (
            OpenAI(api_key=os.environ["GROQ_API_KEY"], base_url="https://api.groq.com/openai/v1"),
            "openai/gpt-oss-120b",
        )
    if os.environ.get("OPENROUTER_API_KEY"):
        print("Using OpenRouter API...")
        return (
            OpenAI(api_key=os.environ["OPENROUTER_API_KEY"], base_url="https://openrouter.ai/api/v1"),
            "openrouter/free",
        )
    if os.environ.get("OPENAI_API_KEY"):
        print("Using OpenAI API...")
        return OpenAI(api_key=os.environ["OPENAI_API_KEY"]), "gpt-4o-mini"

    raise RuntimeError(
        "No OpenAI-compatible key found. Set one of GROQ_API_KEY, "
        "OPENROUTER_API_KEY, or OPENAI_API_KEY in your .env file."
    )


# ---------------------------------------------------------------------------
# Running tools the model picked
# ---------------------------------------------------------------------------

def run_tool_call(call) -> str:
    """Executes ONE tool call from the model and returns the result as text.
    Dispatches on the tool's name instead of assuming it's get_weather.
    """
    name = call.function.name
    func = AVAILABLE_TOOLS.get(name)
    if func is None:
        return f"Error: unknown tool {name!r}."

    try:
        arguments = json.loads(call.function.arguments or "{}")
    except json.JSONDecodeError as e:
        return f"Error: could not parse arguments for {name}: {e}"

    try:
        result = func(**arguments)
    except TypeError as e:  # model sent wrong/missing arguments
        return f"Error: bad arguments for {name}: {e}"

    print(f"  {name}({arguments}) -> {result}")
    return result


def ask_ai_to_choose(question: str, max_turns: int = 5) -> str:
    """Sends the question plus the tool schemas. If the model replies with
    tool_calls, we run them, send the results back, and ask again -- until
    the model answers in plain text (or we hit max_turns).
    """
    client, model = get_client_and_model()
    messages = [{"role": "user", "content": question}]

    for turn in range(1, max_turns + 1):
        response = client.chat.completions.create(
            model=model,
            max_tokens=300,
            messages=messages,
            tools=TOOLS_FOR_MODEL,
        )
        message = response.choices[0].message
        print(f"\n[turn {turn}] Model's raw reply: {message!r}")

        if not message.tool_calls:
            return message.content

        # Record the assistant's decision in the conversation...
        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                {
                    "id": c.id,
                    "type": "function",
                    "function": {"name": c.function.name, "arguments": c.function.arguments},
                }
                for c in message.tool_calls
            ],
        })

        # ...then run each tool and hand its result back to the model.
        for call in message.tool_calls:
            result = run_tool_call(call)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result,
            })

    return "Stopped: the model kept calling tools without giving a final answer."


if __name__ == "__main__":
    question = "what is the Weather in Tokyo?"
    answer = ask_ai_to_choose(question)
    print(f"\nFinal answer: {answer}")
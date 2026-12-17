import os
from dotenv import load_dotenv

load_dotenv()


def ask_openrouter(question: str) -> str:
    """Free. Also OpenAI-shaped. The model name "openrouter/free" auto-routes
    to whichever free model OpenRouter currently has available, so this
    code doesn't go stale if the underlying free model changes.
    """
    from openai import OpenAI

    client = OpenAI(api_key=os.environ["OPENROUTER_API_KEY"], base_url="https://openrouter.ai/api/v1")
    response = client.chat.completions.create(
        model="openrouter/free",
        max_tokens=200,
        messages=[{"role": "user", "content": question}],
    )
    return response.choices[0].message.content



if __name__ == "__main__":
    question = "In one short sentence, what does an AI agent do that a plain chatbot can't?"
    print(ask_openrouter(question))
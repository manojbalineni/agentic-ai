import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()


def ask_anthropic(question: str) -> str:
    """Paid. Anthropic's SDK shape is the one exception among these four:
    it uses .messages.create() instead of .chat.completions.create(), and
    the reply is read from .content[0].text instead of
    .choices[0].message.content. Worth knowing before working with Claude
    directly in a later module.
    """


    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=200,
        messages=[{"role": "user", "content": question}],
    )
    return response.content[0].text


if __name__ == "__main__":
    question = "What is the Capital of france ?"
    answer = ask_anthropic(question)
    print(f"Answer : {answer}")
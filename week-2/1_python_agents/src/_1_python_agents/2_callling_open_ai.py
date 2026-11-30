import os
from dotenv import load_dotenv

load_dotenv()

def ask_openai(question: str) -> str:
    """Paid. Calls OpenAI directly using the standard chat completions shape:
    a list of messages in, a single string answer out.
    """
    from openai import OpenAI

    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=200,
        messages=[{"role": "user", "content": question}],
    )

    print(response)
    print("\n\n")
    return response.choices[0].message.content # 2024



if __name__ == "__main__":
    question = "What is the capital of France?"
    answer = ask_openai(question)
    print(f"Answer: {answer}")
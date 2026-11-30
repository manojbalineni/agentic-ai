import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

def ask_groq(question : str) -> str:
     
     """Free. Groq uses the OpenAI SDK, pointed at Groq's own base_url --
    the request and response shapes are otherwise identical to ask_openai().
    """
     print("Answering question using Groq API...")
     client = OpenAI(api_key=os.environ["GROQ_API_KEY"], base_url="https://api.groq.com/openai/v1")
     response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        max_tokens=200,
        messages=[{"role": "user", "content": question}],
    )
     return response.choices[0].message.content


if __name__ == "__main__":
     question = "What is the capital of India ?"
     answer = ask_groq(question)
     print(f"Answer : {answer}")



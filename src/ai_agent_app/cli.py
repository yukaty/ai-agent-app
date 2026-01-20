import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def call_openai(messages):
    """Call OpenAI's API with the provided messages and return the response."""
    response = client.responses.create(model="gpt-5-nano", input=messages)

    return response.output_text


def main():
    messages = [{"role": "user", "content": "Hello!"}]

    reply = call_openai(messages)
    print("AI: ", reply)


if __name__ == "__main__":
    main()

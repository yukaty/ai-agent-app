import os

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# Constants
SYSTEM_PROMPT = "You are a helpful AI assistant."
DEFAULT_MODEL = "gpt-5-nano"
WELCOME_MESSAGE = "Welcome to the AI Agent Chat! Type 'exit' or 'quit' to leave."
GOODBYE_MESSAGE = "Exiting the chat. Goodbye!"

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def call_openai(messages):
    """Call OpenAI's API with the provided messages and return the response."""
    try:
        response = client.responses.create(model=DEFAULT_MODEL, input=messages)

        return response.output_text
    except OpenAIError as e:
        print(f"OpenAI API error: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error during API call: {e}")
        raise


def main():
    print(WELCOME_MESSAGE)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        user_input = input("User: ")

        if user_input.lower() in {"exit", "quit"}:
            print(GOODBYE_MESSAGE)
            break

        messages.append({"role": "user", "content": user_input})

        reply = call_openai(messages)
        messages.append({"role": "assistant", "content": reply})

        print("AI: ", reply)


if __name__ == "__main__":
    main()

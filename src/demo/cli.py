"""AI Agent CLI"""

import sys

from dotenv import load_dotenv

from .agents import create_chat_agent

EXIT_COMMANDS = {"exit", "quit", "q"}
WELCOME_MESSAGE = "Welcome to the Coffee Expert Chat! Type 'exit', 'quit', or 'q' to leave."
GOODBYE_MESSAGE = "Goodbye!"


def main():
    """Main entry point for the CLI application."""
    load_dotenv()

    print(WELCOME_MESSAGE)

    try:
        agent = create_chat_agent()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    messages = []

    while True:
        try:
            user_input = input("You: ")

            if user_input.lower().strip() in EXIT_COMMANDS:
                print(GOODBYE_MESSAGE)
                break

            if not user_input.strip():
                continue

            messages.append({"role": "user", "content": user_input})

            result = agent.invoke({"messages": messages})
            ai_content = result["messages"][-1].content

            print(f"AI: {ai_content}")

            messages.append({"role": "assistant", "content": ai_content})

        except KeyboardInterrupt:
            print(f"\n{GOODBYE_MESSAGE}")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()

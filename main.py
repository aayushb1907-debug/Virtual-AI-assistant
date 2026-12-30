"""
main.py
-------
Entry point for the Virtual AI Assistant (Mini Alexa).
Project Code: AI-INT-P1-VAA — Nexbridge Technologies AI Internship Program.

Runs offline using only the Python standard library.
Implements the main input -> normalize -> keyword match -> respond loop.
"""

from greetings import get_user_name, build_welcome_message, respond_greeting
from datetime_utils import get_current_time, get_current_date
from calculator import respond_calculator
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
from help_menu import print_help


def respond_fallback() -> str:
    """Friendly fallback response for unrecognized input (FR-12)."""
    return "I'm not sure I understood that — type 'help' to see what I can do."


def main() -> None:
    """Run the Virtual AI Assistant session."""
    print("=" * 43)
    print("        MINI ALEXA - VIRTUAL ASSISTANT")
    print("=" * 43)

    user_name = get_user_name()
    print(f"Assistant: {build_welcome_message(user_name)}")

    while True:
        try:
            raw_input = input("\nYou: ")
        except (KeyboardInterrupt, EOFError):
            print(f"\nAssistant: Goodbye, {user_name}! Have a great day.")
            break

        # Normalize text: lowercase and strip surrounding whitespace
        command = raw_input.strip().lower()

        if not command:
            print("Assistant: Say something, or type 'help' to see available commands.")
            continue

        # Exit intent (FR-11)
        if command in {"exit", "quit", "bye"}:
            print(f"Assistant: Goodbye, {user_name}! Have a great day.")
            break

        # Help intent (FR-10)
        elif "help" in command:
            print(f"Assistant:\n{print_help()}")

        # Greeting intent
        elif command in {"hi", "hello", "hey"} or "greet" in command:
            print(f"Assistant: {respond_greeting(user_name)}")

        # Time & Date intents (FR-03, FR-04)
        elif "time" in command:
            print(f"Assistant: {get_current_time()}")
        elif "date" in command or "today" in command:
            print(f"Assistant: {get_current_date()}")

        # Calculator intent (FR-05)
        elif command.startswith(("calculate", "calc", "math")) or any(
            op in command for op in ("+", "-", "*", "/")
        ):
            print(f"Assistant: {respond_calculator(command)}")

        # Entertainment intents (FR-06, FR-07, FR-08)
        elif "quote" in command:
            print(f"Assistant: {get_random_quote()}")
        elif "joke" in command:
            print(f"Assistant: {get_random_joke()}")
        elif "fact" in command:
            print(f"Assistant: {get_random_fact()}")

        # Game intent (FR-09)
        elif "game" in command or "guess" in command:
            play_guessing_game(user_name)

        # AI/ML/DL Concept Demos (FR-13, FR-14)
        elif "recommend" in command or "activity" in command:
            print(f"Assistant: {recommend_activity()}")
        elif "perceptron" in command or "neuron" in command:
            print(f"Assistant: {perceptron_demo()}")

        # Fallback for unrecognized commands (FR-12)
        else:
            print(f"Assistant: {respond_fallback()}")


if __name__ == "__main__":
    main()

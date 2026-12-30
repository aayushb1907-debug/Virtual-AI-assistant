"""
greetings.py
------------
Handles initial greeting, name capture, and personalized greeting responses.
Demonstrates basic string handling and in-memory session state (FR-01, FR-02).
"""


def get_user_name() -> str:
    """Prompt the user for their name and return a cleaned string."""
    while True:
        name = input("Assistant: Hi! I'm Mini Alexa. What's your name?\nYou: ").strip()
        if name:
            return name
        print("Assistant: Please enter a valid name so I know what to call you!")


def build_welcome_message(user_name: str) -> str:
    """Return the initial welcome message referencing the user's name."""
    return (
        f"Nice to meet you, {user_name}! "
        f"Type 'help' to see what I can do."
    )


def respond_greeting(user_name: str) -> str:
    """Return a friendly greeting using the stored session name."""
    return f"Hello again, {user_name}! How can I help you today?"

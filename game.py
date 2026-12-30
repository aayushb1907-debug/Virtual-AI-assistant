"""
game.py
-------
Implements an interactive number-guessing game with a fixed attempt limit
and higher/lower feedback. Covers FR-09.
"""

import random


def play_guessing_game(user_name: str, low: int = 1, high: int = 20, max_attempts: int = 5) -> None:
    """Run the number-guessing game loop."""
    secret = random.randint(low, high)
    print(f"Assistant: I'm thinking of a number between {low} and {high}. You have {max_attempts} tries.")

    for attempt in range(1, max_attempts + 1):
        raw_guess = input(f"Attempt {attempt}/{max_attempts} — Guess a number: ").strip()
        try:
            guess = int(raw_guess)
        except ValueError:
            print("Assistant: That doesn't look like a whole number. This try still counts — try digits next time!")
            continue

        if guess < secret:
            print("Assistant: Higher!")
        elif guess > secret:
            print("Assistant: Lower!")
        else:
            print(f"Assistant: Spot on, {user_name}! You guessed {secret} in {attempt} attempt(s)!")
            return

    print(f"Assistant: Out of tries, {user_name}! The number I was thinking of was {secret}.")

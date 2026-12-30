"""
content.py
----------
Stores predefined lists of motivational quotes, jokes, and random facts,
and returns random entries using Python's built-in random module.
Covers FR-06 (quotes), FR-07 (jokes), and FR-08 (facts).
"""

import random

QUOTES = [
    "The best way to predict the future is to invent it. — Alan Kay",
    "First, solve the problem. Then, write the code. — John Johnson",
    "Every expert was once a beginner. Keep building!",
    "Small consistent steps beat occasional giant leaps.",
    "Programs must be written for people to read, and only incidentally for machines to execute.",
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "How many programmers does it take to change a light bulb? None — that's a hardware problem.",
    "There are 10 types of people in the world: those who understand binary, and those who don't.",
    "Why did the Python programmer wear glasses? Because they couldn't C.",
]

FACTS = [
    "The term 'Artificial Intelligence' was coined in 1956 at the Dartmouth Conference.",
    "Python is named after the British comedy group Monty Python, not the snake.",
    "The first electronic computer bug was literally a moth stuck in a relay in 1947.",
    "The perceptron was invented by Frank Rosenblatt in 1958.",
    "Honey never spoils — archaeologists have found edible honey in ancient Egyptian tombs.",
]


def get_random_quote() -> str:
    """Return a random motivational quote."""
    return random.choice(QUOTES)


def get_random_joke() -> str:
    """Return a random programming/general joke."""
    return random.choice(JOKES)


def get_random_fact() -> str:
    """Return a random interesting fact."""
    return random.choice(FACTS)

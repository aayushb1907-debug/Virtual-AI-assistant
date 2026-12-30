"""
calculator.py
-------------
Performs basic arithmetic operations (+, -, *, /) with exception handling
for invalid input and division by zero. Covers FR-05.
"""

import re


def parse_expression(text: str):
    """
    Parse a math expression from user input such as:
    'calculate 12 + 8', 'calc 5/0', or '10 * 3'.
    Returns (num1, operator, num2) or None if parsing fails.
    """
    # Remove leading command words
    cleaned = re.sub(r"^(calculate|calc|math)\s*", "", text.strip(), flags=re.IGNORECASE)
    pattern = r"^(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)$"
    match = re.match(pattern, cleaned)
    if not match:
        return None
    num1 = float(match.group(1))
    operator = match.group(2)
    num2 = float(match.group(3))
    return num1, operator, num2


def calculate(num1: float, operator: str, num2: float) -> str:
    """Execute the arithmetic operation safely and format the output."""
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "I can't divide by zero — try a different number."
        result = num1 / num2
    else:
        return "Unsupported operator. Please use +, -, *, or /."

    # Display clean integer formatting if the result is a whole number
    if result.is_integer():
        return f"The result is {int(result)}."
    return f"The result is {round(result, 4)}."


def respond_calculator(user_input: str) -> str:
    """Handle a calculation command from the user."""
    parsed = parse_expression(user_input)
    if parsed is None:
        return (
            "Please provide a valid calculation like: "
            "'calculate 12 + 8' or 'calculate 10 / 2'."
        )
    num1, operator, num2 = parsed
    return calculate(num1, operator, num2)

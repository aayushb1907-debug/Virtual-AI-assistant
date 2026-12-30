"""
help_menu.py
------------
Displays the formatted help menu listing all supported commands.
Covers FR-10.
"""


def print_help() -> str:
    """Return a formatted list of all available commands."""
    return (
        "Here are the commands I understand:\n"
        "  - hello / hi       greet the assistant\n"
        "  - time             show current time\n"
        "  - date             show current date\n"
        "  - calculate        do a calculation (e.g., 'calculate 12 + 8')\n"
        "  - quote            get a motivational quote\n"
        "  - joke             tell a joke\n"
        "  - fact             share a random fact\n"
        "  - game             play the number guessing game\n"
        "  - recommend        AI concept demo: rule-based activity recommendation\n"
        "  - perceptron       DL concept demo: single artificial neuron calculation\n"
        "  - help             show this help menu\n"
        "  - exit / quit      exit the assistant"
    )

# Virtual AI Assistant (Mini Alexa)

**Project Code:** `AI-INT-P1-VAA`  
**Track:** Nexbridge Technologies AI Internship Program — Beginner Track

A 100% offline, rule-based console virtual assistant built using only the **Python 3 standard library** (`datetime`, `random`, `re`).

## Features Implemented (FR-01 to FR-14)
- **Greeting & Session Memory:** Captures and reuses your name throughout the session.
- **Date & Time Reporting:** Displays the current system date and time.
- **Basic Calculator:** Supports `+`, `-`, `*`, and `/` with safe handling for division by zero and invalid input.
- **Entertainment:** Random motivational quotes, jokes, and facts.
- **Number Guessing Game:** Interactive 1–20 guessing game with a 5-attempt limit and higher/lower hints.
- **Rule-Based Activity Recommender (AI Demo):** Recommends an activity based on the current hour using `if-elif-else` logic.
- **Simplified Perceptron (DL Demo):** Computes a weighted sum with fixed weights (`w1=0.6`, `w2=0.8`), bias (`-0.7`), and a step activation function outputting `0` or `1`.
- **Help Menu, Fallback Handling & Graceful Exit.**

## Folder Structure
```text
virtual-ai-assistant/
├── main.py             # Entry point and main input/response loop
├── greetings.py        # Greeting logic and name capture
├── datetime_utils.py   # Current date and time reporting
├── calculator.py       # Expression parsing and arithmetic
├── content.py          # Quotes, jokes, and facts lists
├── game.py             # Number guessing game
├── ai_concepts.py      # Rule-based recommender & perceptron demo
├── help_menu.py        # Prints available commands
└── README.md           # Project documentation
```

## How to Run
1. Make sure **Python 3.x** is installed.
2. Open a terminal inside the `virtual-ai-assistant/` folder.
3. Run:
   ```bash
   python main.py
   ```
   *(or `python3 main.py` on macOS/Linux)*

## Available Commands
| Command | Description |
| :--- | :--- |
| `hello` / `hi` | Greet the assistant |
| `time` | Show current time |
| `date` | Show current date |
| `calculate <a op b>` | Perform math (e.g., `calculate 12 + 8`) |
| `quote` | Get a random motivational quote |
| `joke` | Tell a random joke |
| `fact` | Share a random fact |
| `game` | Play the number guessing game |
| `recommend` | AI concept demo: time-of-day activity recommendation |
| `perceptron` | DL concept demo: single artificial neuron calculation |
| `help` | Show all supported commands |
| `exit` / `quit` / `bye` | Exit the assistant gracefully |

## Conceptual Mapping (for Mentor Review)
- **Rule-Based AI:** `main.py` routes normalized text using explicit keyword rules.
- **ML Analogy (Classification & Decision Trees):** `recommend_activity()` in `ai_concepts.py` classifies the current hour into an activity category using branching conditions.
- **DL Analogy (Perceptron / Forward Propagation):** `perceptron_demo()` in `ai_concepts.py` calculates `z = x1*w1 + x2*w2 + b` and applies a step activation function.

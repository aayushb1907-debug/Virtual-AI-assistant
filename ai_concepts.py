"""
ai_concepts.py
--------------
Educational demonstrations of AI, ML, and DL concepts using plain Python:
1. Rule-Based Activity Recommendation (FR-13) — illustrates if/elif decision logic
   and simple classification analogies.
2. Simplified Perceptron Demo (FR-14) — illustrates an artificial neuron with
   inputs, fixed weights, bias, forward propagation, and a step activation function.
"""

from datetime import datetime


def recommend_activity() -> str:
    """
    AI Concept: Rule-Based System & Decision Tree Analogy
    Recommends an activity based on the current hour using if-elif-else rules.
    """
    hour = datetime.now().hour

    if 5 <= hour < 10:
        return "It's morning! Rule-based recommendation: Have a good breakfast and plan your day."
    elif 10 <= hour < 12:
        return "It's late morning! Rule-based recommendation: Great time for focused study or coding."
    elif 12 <= hour < 15:
        return "It's afternoon! Rule-based recommendation: Take a break and have lunch."
    elif 15 <= hour < 18:
        return "It's late afternoon! Rule-based recommendation: Review what you learned today or take a short walk."
    elif 18 <= hour < 22:
        return "It's evening! Rule-based recommendation: Wind down, have dinner, and relax."
    else:
        return "It's late at night! Rule-based recommendation: Get some rest so you're fresh tomorrow."


def perceptron_demo() -> str:
    """
    DL Concept: Single Artificial Neuron (Perceptron)
    Demonstrates forward propagation with 2 numeric inputs, fixed weights,
    a bias, and a step activation function:
        z = (x1 * w1) + (x2 * w2) + bias
        output = 1 if z > 0 else 0
    No training or external libraries are used.
    """
    print("\n--- Simplified Perceptron Demo (DL Concept) ---")
    print("Formula: z = (x1 * w1) + (x2 * w2) + bias")
    print("Fixed weights: w1 = 0.6, w2 = 0.8 | Fixed bias: -0.7")
    print("Activation: step function -> 1 if z > 0 else 0")

    try:
        x1 = float(input("Enter first input (x1, e.g., 0 or 1): ").strip())
        x2 = float(input("Enter second input (x2, e.g., 0 or 1): ").strip())
    except ValueError:
        return "Invalid numeric input. Please enter numbers like 0, 1, or 0.5."

    w1, w2 = 0.6, 0.8
    bias = -0.7

    weighted_sum = (x1 * w1) + (x2 * w2) + bias
    output = 1 if weighted_sum > 0 else 0

    return (
        f"Weighted sum (z) = ({x1} * {w1}) + ({x2} * {w2}) + ({bias}) = {round(weighted_sum, 4)}\n"
        f"Step activation output = {output}"
    )

"""Prompt-engineering documentation and comparison."""

COMPARISON_QUESTION = (
    "Which Christopher Nolan movie has the higher IMDb rating?"
)

PROMPT_A = """
Answer the question using the retrieved movie information.
Be helpful and concise.
"""

PROMPT_B = """
You are a reliable movie database assistant.
Only use verified retrieved movie information.
Compare IMDb ratings carefully before answering.
Do not guess.
If the answer cannot be verified, say:
I do not have enough verified information.
"""

def prompt_strategy_summary():
    """Explain why the stronger prompt is preferred."""
    return {
        "Prompt A": "General answering instructions.",
        "Prompt B": (
            "Adds grounding, comparison, anti-guessing, and refusal rules."
        ),
        "Conclusion": (
            "Prompt B is preferred because it gives the model stronger "
            "constraints against unsupported answers."
        ),
    }

if __name__ == "__main__":
    for key, value in prompt_strategy_summary().items():
        print(f"{key}: {value}")

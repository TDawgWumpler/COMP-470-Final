"""Responsible-AI considerations for the movie assistant."""

RESPONSIBLE_AI = {
    "Hallucination Reduction": (
        "RAG, structured tools, and explicit grounding instructions reduce "
        "unsupported movie facts. Unknown information should not be guessed."
    ),
    "Transparency": (
        "The interface explains that the database is limited and can display "
        "retrieved records used to support responses."
    ),
    "Privacy": (
        "The application does not require personal information. Conversation "
        "history is maintained during the active application session."
    ),
    "Bias and Limitations": (
        "The small dataset is not representative of all movies or audiences."
    ),
    "Future Improvements": (
        "Expand the curated dataset, add source URLs, strengthen evaluation, "
        "and add user preference controls."
    ),
}

if __name__ == "__main__":
    for topic, text in RESPONSIBLE_AI.items():
        print(f"{topic}: {text}\n")

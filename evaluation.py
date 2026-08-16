"""Repeatable evaluation set for the movie assistant."""

import pandas as pd
from assistant import MovieAssistant

TEST_CASES = [
    ("What genre is Inception?", "Action, Adventure, Sci-Fi"),
    ("Who directed Titanic?", "James Cameron"),
    ("What year was Toy Story released?", "1995"),
    ("Which movie has the highest IMDb rating?", "The Dark Knight"),
    ("Who directed The Dark Knight?", "Christopher Nolan"),
    ("What genre is Finding Nemo?", "Animation, Adventure, Family"),
    ("What year was Inception released?", "2010"),
    ("Which movies are animated?", "Toy Story and Finding Nemo"),
    ("What is Titanic's IMDb rating?", "7.9"),
    (
        "Which Christopher Nolan movie has the higher rating?",
        "The Dark Knight",
    ),
]

def run_evaluation():
    """Run the test questions and record generated results."""
    assistant = MovieAssistant()
    rows = []

    for question, expected in TEST_CASES:
        result = assistant.answer(question, history=[])

        rows.append({
            "Question": question,
            "Expected Answer": expected,
            "AI Response": result["answer"],
            "Response Time": round(result["response_time"], 2),
            "Tools Used": ", ".join(result["tools_used"]),
        })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    print(run_evaluation().to_string(index=False))

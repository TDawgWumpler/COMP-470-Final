"""Input validation and user-friendly error handling."""

MAX_INPUT_LENGTH = 500

def validate_question(question):
    """Validate and normalize a user question."""
    if question is None:
        return False, "Please enter a question."

    question = question.strip()

    if not question:
        return False, "Please enter a question."

    if len(question) > MAX_INPUT_LENGTH:
        return False, f"Please keep your question under {MAX_INPUT_LENGTH} characters."

    return True, question

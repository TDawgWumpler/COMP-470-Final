"""Conversation-memory utilities."""

from config import MAX_HISTORY_MESSAGES

def add_message(history, role, content):
    """Add one message and keep only the most recent messages."""
    history.append({"role": role, "content": content})
    return trim_history(history)

def trim_history(history):
    """Limit conversation size so prompts do not grow indefinitely."""
    if len(history) > MAX_HISTORY_MESSAGES:
        del history[:-MAX_HISTORY_MESSAGES]
    return history

def get_messages(history):
    """Return history in LLM message format."""
    return list(history)

def clear_history():
    """Return an empty conversation history."""
    return []

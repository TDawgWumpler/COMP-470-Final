"""Streamlit user interface for the Movie Recommendation Assistant."""

import streamlit as st

from assistant import MovieAssistant
from error_handling import validate_question

st.set_page_config(
    page_title="Movie Recommendation Assistant",
    page_icon="🎬",
    layout="centered",
)

@st.cache_resource
def load_assistant():
    """Load the assistant once and reuse it across Streamlit reruns."""
    return MovieAssistant()

assistant = load_assistant()

if "history" not in st.session_state:
    st.session_state.history = []

st.title("🎬 Movie Recommendation Assistant")
st.caption(
    "Domain-specific AI assistant using RAG, conversation memory, "
    "and movie database tools."
)

with st.sidebar:
    st.header("About")
    st.write(
        "This class project answers questions using a small verified movie "
        "database. It is not a complete movie database."
    )

    if st.button("Clear Conversation"):
        st.session_state.history = []
        st.rerun()

for message in st.session_state.history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input(
    "Ask about a movie, director, genre, or rating..."
)

if prompt:
    valid, cleaned = validate_question(prompt)

    if not valid:
        st.error(cleaned)
        st.stop()

    with st.chat_message("user"):
        st.markdown(cleaned)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = assistant.answer(
                    cleaned,
                    history=st.session_state.history,
                )

                st.markdown(result["answer"])
                st.session_state.history = result["history"]

                if result["tools_used"]:
                    st.caption(
                        "Tools used: " + ", ".join(result["tools_used"])
                    )

                with st.expander("Retrieved Sources"):
                    for source in result["retrieved"]:
                        st.write(f"Similarity: {source['score']:.3f}")
                        st.code(source["chunk"])

                st.caption(
                    f"Response time: {result['response_time']:.2f} seconds"
                )

            except Exception:
                st.error(
                    "The assistant could not process the request. "
                    "Check that the selected LLM is configured and running."
                )

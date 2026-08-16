# 🎬 Movie Recommendation Assistant

A domain-specific AI assistant built as a computer science course project.

## Features

- Domain-specific movie assistant
- Llama 3.2 through Ollama for local development
- Optional OpenAI provider for public deployment
- Retrieval-Augmented Generation (RAG)
- Sentence Transformer embeddings
- Cosine-similarity retrieval
- Multi-turn conversation memory
- LLM tools/function calling
- Streamlit conversational interface
- Input validation and error handling
- Evaluation and prompt-engineering experiments
- Responsible-AI documentation

## Problem

Generic chatbots can provide unsupported or inconsistent movie information.
This project creates a smaller domain-specific assistant that answers questions
using a controlled movie dataset.

## Target Users

Students and casual movie viewers who want quick information about movies,
directors, genres, release years, and ratings in the project's database.

## Architecture

```text
User
  ↓
Streamlit UI
  ↓
Input Validation
  ↓
Movie Assistant
  ├── Conversation Memory
  ├── RAG Retriever
  │    └── Sentence Transformer + Cosine Similarity
  └── LLM
       └── Function Calling → Movie Tools
  ↓
Final Answer + Sources + Tool Information
```

## Project Structure

```text
movie-recommendation-assistant/
├── app.py
├── assistant.py
├── memory.py
├── tools.py
├── retrieval.py
├── movie_data.py
├── config.py
├── error_handling.py
├── evaluation.py
├── prompt_evaluation.py
├── responsible_ai.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── docs/
    ├── architecture.md
    ├── evaluation.md
    └── responsible_ai.md
```

## Local Installation

Use Python 3.10+.

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd movie-recommendation-assistant
```


#### 2. Upload the `docs` folder

Your local project has:

```text
docs/
├── architecture.md
├── evaluation.md
└── responsible_ai.md

## Conversation Memory

The assistant stores recent user and assistant messages in Streamlit session
state. This allows follow-up questions such as:

```text
What genre is Inception?
Who directed it?
What year was it released?
```

## RAG

The question and movie records are converted into embeddings using
`all-MiniLM-L6-v2`. Cosine similarity is used to retrieve the top matching
movie records. Those records are included in the LLM context.

## Tools / Function Calling

The assistant provides these domain-specific functions:

- `find_movie`
- `find_movies_by_director`
- `highest_rated_movie`
- `movies_by_genre`
- `list_movies`

The LLM can request a function, the application executes it, and the result is
returned to the LLM for the final answer.

## Evaluation

Run:

```bash
python evaluation.py
```

The evaluation records expected answers, generated answers, response time, and
tools used.

The project evaluates accuracy, relevance, groundedness, clarity, retrieval,
hallucination behavior, and prompt strategies.

## Responsible AI

The assistant is transparent about its limited database, does not require
personal information, and is instructed not to invent unsupported facts.

See:

- `docs/responsible_ai.md`
- `docs/evaluation.md`
- `docs/architecture.md`

## Public Deployment

Ollama is designed for local model execution. A public Streamlit deployment
should therefore use an API-accessible model.

For OpenAI deployment, set:

```text
LLM_PROVIDER=openai
OPENAI_MODEL=gpt-4o-mini
```

Configure `OPENAI_API_KEY` as a deployment secret. Never commit an API key to
GitHub.

For Streamlit Community Cloud:

1. Push the repository to GitHub.
2. Create a Streamlit Community Cloud application.
3. Select this repository.
4. Select `app.py`.
5. Add `OPENAI_API_KEY` as a secret.
6. Set `LLM_PROVIDER` to `openai`.
7. Deploy.

## Limitations

The current dataset contains only five movies. It is a demonstration dataset,
not a complete movie database.

RAG retrieval can also return imperfect matches, so evaluation is important.
LLMs can still make mistakes even with grounding and tools.

## GitHub Commit Progression

Use real commits as the project develops, such as:

```text
Initial movie dataset
Add LLM integration
Add embedding retrieval
Add RAG prompting
Add conversation memory
Add movie tools and function calling
Add Streamlit interface
Add evaluation
Add responsible AI documentation
Prepare deployment
```

Do not fabricate historical commits.

## Requirement Mapping

| Requirement | Implementation |
|---|---|
| Domain-specific assistant | `assistant.py` |
| System prompt | `assistant.py` |
| LLM integration | Ollama/OpenAI |
| Prompt engineering | `assistant.py`, `prompt_evaluation.py` |
| RAG | `retrieval.py` |
| Embeddings | Sentence Transformers |
| Conversation memory | `memory.py` |
| Tools/function calling | `tools.py`, `assistant.py` |
| Context-aware responses | RAG + memory |
| User interface | `app.py` |
| Error handling | `error_handling.py` |
| Input validation | `error_handling.py` |
| Evaluation | `evaluation.py` |
| Responsible AI | `responsible_ai.py` |
| Documentation | README + docs |
| Version control | GitHub |
| Deployment | Streamlit Community Cloud |

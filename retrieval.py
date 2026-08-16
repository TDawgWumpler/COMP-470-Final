"""RAG retrieval using Sentence Transformer embeddings and cosine similarity."""

from sentence_transformers import SentenceTransformer, util
from config import TOP_K
from movie_data import MOVIE_CHUNKS

class MovieRetriever:
    """Retrieve the most relevant movie records for a question."""

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = self.model.encode(
            MOVIE_CHUNKS, convert_to_tensor=True
        )

    def retrieve(self, question, top_k=TOP_K):
        """Return the top matching chunks and similarity scores."""
        if not question or not question.strip():
            return []

        question_embedding = self.model.encode(
            question, convert_to_tensor=True
        )
        scores = util.cos_sim(question_embedding, self.embeddings)[0]
        indices = scores.argsort(descending=True)[:top_k]

        return [
            {
                "chunk": MOVIE_CHUNKS[index],
                "score": float(scores[index].item())
            }
            for index in indices
        ]

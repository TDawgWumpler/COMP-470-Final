"""Movie data used by the domain-specific assistant."""

MOVIES = [
    {"title": "The Dark Knight", "genre": ["Action", "Crime", "Drama"],
     "director": "Christopher Nolan", "release_year": 2008, "imdb_rating": 9.0},
    {"title": "Inception", "genre": ["Action", "Adventure", "Sci-Fi"],
     "director": "Christopher Nolan", "release_year": 2010, "imdb_rating": 8.8},
    {"title": "Toy Story", "genre": ["Animation", "Adventure", "Comedy"],
     "director": "John Lasseter", "release_year": 1995, "imdb_rating": 8.3},
    {"title": "Finding Nemo", "genre": ["Animation", "Adventure", "Family"],
     "director": "Andrew Stanton", "release_year": 2003, "imdb_rating": 8.2},
    {"title": "Titanic", "genre": ["Drama", "Romance"],
     "director": "James Cameron", "release_year": 1997, "imdb_rating": 7.9},
]

def movie_to_text(movie):
    """Convert a movie record into text for embedding retrieval."""
    return (
        f"Title: {movie['title']}\n"
        f"Genre: {', '.join(movie['genre'])}\n"
        f"Director: {movie['director']}\n"
        f"Release Year: {movie['release_year']}\n"
        f"IMDb Rating: {movie['imdb_rating']}"
    )

MOVIE_CHUNKS = [movie_to_text(movie) for movie in MOVIES]

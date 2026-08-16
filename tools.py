"""Domain-specific tools and function schemas."""

import json
from movie_data import MOVIES

def find_movie(title):
    """Find a movie by title."""
    title = title.strip().lower()
    for movie in MOVIES:
        if title in movie["title"].lower() or movie["title"].lower() in title:
            return movie
    return {"error": "Movie not found in the movie database."}

def find_movies_by_director(director):
    """Find all movies directed by a person."""
    director = director.strip().lower()
    results = [m for m in MOVIES if director in m["director"].lower()]
    return results or {"error": "No movies by that director were found."}

def highest_rated_movie():
    """Return the highest-rated movie."""
    return max(MOVIES, key=lambda movie: movie["imdb_rating"])

def movies_by_genre(genre):
    """Find movies containing a genre."""
    genre = genre.strip().lower()
    results = [
        m for m in MOVIES
        if any(genre == item.lower() for item in m["genre"])
    ]
    return results or {"error": "No movies in that genre were found."}

def list_movies():
    """Return all movies."""
    return MOVIES

TOOL_FUNCTIONS = {
    "find_movie": find_movie,
    "find_movies_by_director": find_movies_by_director,
    "highest_rated_movie": highest_rated_movie,
    "movies_by_genre": movies_by_genre,
    "list_movies": list_movies,
}

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "find_movie",
            "description": "Find information about one movie by title.",
            "parameters": {
                "type": "object",
                "properties": {"title": {"type": "string"}},
                "required": ["title"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "find_movies_by_director",
            "description": "Find movies directed by a specific director.",
            "parameters": {
                "type": "object",
                "properties": {"director": {"type": "string"}},
                "required": ["director"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "highest_rated_movie",
            "description": "Find the movie with the highest IMDb rating.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "movies_by_genre",
            "description": "Find movies containing a specific genre.",
            "parameters": {
                "type": "object",
                "properties": {"genre": {"type": "string"}},
                "required": ["genre"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_movies",
            "description": "List all movies in the database.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

def execute_tool(name, arguments):
    """Execute a validated tool request."""
    if name not in TOOL_FUNCTIONS:
        return {"error": f"Unknown tool: {name}"}
    try:
        return TOOL_FUNCTIONS[name](**arguments)
    except Exception as exc:
        return {"error": f"Tool execution failed: {exc}"}

def execute_tool_json(name, arguments):
    """Return a tool result as JSON text for the LLM."""
    return json.dumps(execute_tool(name, arguments), indent=2)

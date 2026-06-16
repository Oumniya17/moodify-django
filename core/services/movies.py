import random
import requests
from django.conf import settings
from django.core.cache import cache

CACHE_TIME = 60 * 60  # 1 hora
GENRES = {"feliz": "35", "triste": "18", "emocionado": "28", "relajado": "10749"}


def get_movie_by_mood(mood):
    key = f"movie_{mood}"
    cached = cache.get(key)
    if cached:
        return cached

    genre = GENRES.get(mood, "35")
    url = (
        f"https://api.themoviedb.org/3/discover/movie"
        f"?api_key={settings.TMDB_API_KEY}&with_genres={genre}&language=es"
    )
    try:
        results = requests.get(url, timeout=10).json().get("results", [])
    except requests.RequestException:
        return None

    if not results:
        return None

    movie = random.choice(results)
    cache.set(key, movie, CACHE_TIME)
    return movie

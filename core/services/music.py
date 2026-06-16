import random
import requests
from django.core.cache import cache

CACHE_TIME = 60 * 60
QUERIES = {"feliz": "happy", "triste": "sad",
           "emocionado": "party", "relajado": "chill"}


def get_music_by_mood(mood):
    query = QUERIES.get(mood, "happy")
    key = f"music_{query}"
    cached = cache.get(key)
    if cached:
        return cached

    url = f"https://api.deezer.com/search?q={query}"
    try:
        tracks = requests.get(url, timeout=10).json().get("data", [])
    except requests.RequestException:
        tracks = []

    if tracks:
        t = random.choice(tracks)
        data = {"title": t["title"], "artist": t["artist"]["name"], "preview": t["preview"]}
    else:
        data = {"title": "Playlist", "artist": "Moodify", "preview": None}

    cache.set(key, data, CACHE_TIME)
    return data

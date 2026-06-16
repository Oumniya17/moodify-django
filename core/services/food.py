import random
import requests
from django.core.cache import cache

CACHE_TIME = 60 * 60
QUERIES = {"feliz": "pizza", "triste": "chocolate",
           "emocionado": "burger", "relajado": "sushi"}


def get_food_by_mood(mood):
    query = QUERIES.get(mood, "pizza")
    key = f"food_{query}"
    cached = cache.get(key)
    if cached:
        return cached

    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={query}"
    try:
        meals = requests.get(url, timeout=10).json().get("meals")
    except requests.RequestException:
        meals = None

    data = "🍿 Palomitas"
    if meals:
        data = random.choice(meals)["strMeal"]

    cache.set(key, data, CACHE_TIME)
    return data

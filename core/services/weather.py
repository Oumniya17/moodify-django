import requests
from django.conf import settings
from django.core.cache import cache

CACHE_TIME = 60 * 30  # 30 min


def get_weather(city):
    if not city:
        return None
    key = f"weather_{city.lower()}"
    cached = cache.get(key)
    if cached:
        return cached

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={settings.OPENWEATHER_API_KEY}&units=metric&lang=es"
    )
    try:
        r = requests.get(url, timeout=10).json()
    except requests.RequestException:
        return None

    if str(r.get("cod")) != "200":
        return None

    data = {
        "temp": round(r["main"]["temp"]),
        "description": r["weather"][0]["description"],
    }
    cache.set(key, data, CACHE_TIME)
    return data

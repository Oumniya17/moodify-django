import requests
from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse

from .models import Experience
from .services.movies import get_movie_by_mood
from .services.weather import get_weather
from .services.food import get_food_by_mood
from .services.music import get_music_by_mood


def home(request):
    return render(request, "core/index.html")


def explore(request):
    url = f"https://api.themoviedb.org/3/trending/movie/week?api_key={settings.TMDB_API_KEY}"
    try:
        movies = requests.get(url, timeout=10).json().get("results", [])
    except requests.RequestException:
        movies = []
    return render(request, "core/explore.html", {"movies": movies})


def movie_detail(request, movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={settings.TMDB_API_KEY}&language=es"
    try:
        return JsonResponse(requests.get(url, timeout=10).json())
    except requests.RequestException:
        return JsonResponse({"error": "No se pudo cargar la película"}, status=500)


def movie_trailer(request, movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={settings.TMDB_API_KEY}&language=en-US"
    try:
        videos = requests.get(url, timeout=10).json().get("results", [])
    except requests.RequestException:
        videos = []
    trailer = next((v for v in videos if v.get("type") == "Trailer" and v.get("site") == "YouTube"), None)
    return JsonResponse({"key": trailer["key"] if trailer else None})


def vibes(request, vibe_type=None):
    if not vibe_type:
        return render(request, "core/vibes.html", {"movies": None, "type": None})

    genres = {"animarme": 35, "energia": 12, "chill": 16, "adrenalina": 28}
    genre = genres.get(vibe_type, 35)
    url = f"https://api.themoviedb.org/3/discover/movie?api_key={settings.TMDB_API_KEY}&with_genres={genre}&language=es"
    try:
        movies = requests.get(url, timeout=10).json().get("results", [])
    except requests.RequestException:
        movies = []
    return render(request, "core/vibes.html", {"movies": movies, "type": vibe_type})


def docs(request):
    return render(request, "core/docs.html")


def generate(request):
    if request.method != "POST":
        return render(request, "core/index.html")

    mood = request.POST.get("mood", "feliz")
    city = request.POST.get("city", "")
    group = request.POST.get("group", "")

    movie = get_movie_by_mood(mood)
    weather = get_weather(city)
    food = get_food_by_mood(mood)
    music = get_music_by_mood(mood)

    Experience.objects.create(
        mood=mood, city=city, group=group,
        movie_title=movie.get("title", "") if movie else "",
        music_title=music.get("title", ""),
        food=food,
    )

    return render(request, "core/result.html", {
        "movie": movie, "mood": mood, "city": city,
        "group": group, "weather": weather, "food": food, "music": music,
    })


def history(request):
    experiences = Experience.objects.all()[:20]
    return render(request, "core/history.html", {"experiences": experiences})

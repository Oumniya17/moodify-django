from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("explore/", views.explore, name="explore"),
    path("movie/<int:movie_id>/", views.movie_detail, name="movie_detail"),
    path("movie/<int:movie_id>/trailer/", views.movie_trailer, name="movie_trailer"),
    path("vibes/", views.vibes, name="vibes"),
    path("vibes/<str:vibe_type>/", views.vibes, name="vibes_type"),
    path("docs/", views.docs, name="docs"),
    path("generate/", views.generate, name="generate"),
    path("history/", views.history, name="history"),
]

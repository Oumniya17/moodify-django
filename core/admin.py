from django.contrib import admin
from .models import Experience


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("mood", "city", "group", "movie_title", "created_at")
    list_filter = ("mood", "created_at")
    search_fields = ("city", "movie_title", "music_title")

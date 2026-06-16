from django.db import models


class Experience(models.Model):
    """Cada experiencia generada por el usuario queda guardada (historial)."""
    mood = models.CharField("Estado de ánimo", max_length=50)
    city = models.CharField("Ciudad", max_length=100)
    group = models.CharField("Con quién", max_length=50, blank=True)
    movie_title = models.CharField("Película", max_length=200, blank=True)
    music_title = models.CharField("Música", max_length=200, blank=True)
    food = models.CharField("Comida", max_length=200, blank=True)
    created_at = models.DateTimeField("Creada el", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Experiencia"
        verbose_name_plural = "Experiencias"

    def __str__(self):
        return f"{self.mood} · {self.city} ({self.created_at:%d/%m/%Y %H:%M})"

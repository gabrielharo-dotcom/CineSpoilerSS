from django.db import models

# NUEVO: Entidad para categorizar películas
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    director = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    release_date = models.DateField()
    # NUEVO: Relación Muchos a Muchos
    genres = models.ManyToManyField(Genre, related_name='movies')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
from django.contrib import admin
from .models import Movie, Genre

# NUEVO: Registro simple para Géneros
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'country', 'release_date', 'is_active')
    list_filter = ('is_active', 'country', 'release_date', 'genres')
    search_fields = ('title', 'director', 'country')
    # NUEVO: Interfaz mejorada para seleccionar múltiples géneros
    filter_horizontal = ('genres',)
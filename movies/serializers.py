from rest_framework import serializers
from .models import Movie, Genre

# NUEVO: Serializador para Género
class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ('id', 'name')

class MovieSerializer(serializers.ModelSerializer):
    # CAMBIO: Mostramos los géneros anidados (solo lectura para simplificar esta etapa)
    genres = GenreSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = (
            'id', 
            'title', 
            'director', 
            'description', 
            'country', 
            'release_date', 
            'genres', # IMPORTANTE: Incluido en la respuesta
            'is_active'
        )
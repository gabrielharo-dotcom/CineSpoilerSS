from rest_framework import serializers
from .models import Review

# NUEVO: Serializador para manejar la lógica de entrada/salida de reseñas
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = (
            'id',
            'movie', # Aquí enviaremos el ID de la película
            'author_name',
            'rating',
            'content',
            'created_at'
        )
from rest_framework import viewsets
from .models import Review
from .serializers import ReviewSerializer

# NUEVO: Vista estándar para CRUD de reseñas
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
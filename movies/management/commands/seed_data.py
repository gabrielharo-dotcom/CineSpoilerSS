from django.core.management.base import BaseCommand
from movies.models import Movie, Genre
from reviews.models import Review

# NUEVO: Comando personalizado para ingestar datos de prueba en Cinespoilers
class Command(BaseCommand):
    help = 'Ingesta datos de prueba iniciales para Cinespoilers'

    def handle(self, *args, **kwargs):
        # 1. Limpiamos datos previos para evitar duplicados si corres el comando 2 veces
        Review.objects.all().delete()
        Movie.objects.all().delete()
        Genre.objects.all().delete()

        # 2. Creamos Géneros
        genre_sci_fi = Genre.objects.create(name='Ciencia Ficción')
        genre_action = Genre.objects.create(name='Acción')
        genre_drama = Genre.objects.create(name='Drama')

        # 3. Creamos Películas
        movie1 = Movie.objects.create(
            title='The Matrix',
            director='Lana Wachowski, Lilly Wachowski',
            description='Un hacker descubre que la realidad es una simulación.',
            country='USA',
            release_date='1999-03-31'
        )
        # Asignamos la relación muchos a muchos
        movie1.genres.add(genre_sci_fi, genre_action)

        movie2 = Movie.objects.create(
            title='Interstellar',
            director='Christopher Nolan',
            description='Exploradores viajan por un agujero de gusano para salvar a la humanidad.',
            country='USA',
            release_date='2014-11-07'
        )
        movie2.genres.add(genre_sci_fi, genre_drama)

        # 4. Creamos Reseñas (Ingesta para la nueva app)
        Review.objects.create(
            movie=movie1,
            author_name='NeoFan99',
            rating=5,
            content='¡La mejor película, el giro del final es increíble!'
        )
        
        Review.objects.create(
            movie=movie2,
            author_name='AstroCritic',
            rating=4,
            content='Visualmente hermosa, aunque el final me dejó confundido.'
        )

        # Mensaje de éxito en la consola
        self.stdout.write(self.style.SUCCESS('¡Base de datos poblada con éxito!'))
from django.db import models


class Movie(models.Model):
    """Película en cartelera."""
    title = models.CharField(max_length=255)
    description = models.TextField()
    poster_url = models.URLField(max_length=500)
    duration_min = models.IntegerField()
    genre = models.CharField(max_length=100)
    rating = models.FloatField()
    release_date = models.DateField()
    is_now_showing = models.BooleanField(default=True)

    class Meta:
        ordering = ['-release_date']

    def __str__(self):
        return self.title


class Theater(models.Model):
    """Sala de cine."""
    name = models.CharField(max_length=100)
    capacity = models.IntegerField()

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Showtime(models.Model):
    """Función / horario de una película en una sala."""
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='showtimes')
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE, related_name='showtimes')
    start_time = models.DateTimeField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    language = models.CharField(max_length=10, default='ES')

    class Meta:
        ordering = ['start_time']

    def __str__(self):
        return f'{self.movie.title} — {self.theater.name} — {self.start_time}'

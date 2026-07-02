from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Movie, Theater, Showtime
from .serializers import (
    MovieSerializer,
    MovieDetailSerializer,
    TheaterSerializer,
    ShowtimeSerializer,
)


class MovieViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/movies/ — cartelera. GET /api/movies/:id/ — detalle con showtimes."""
    queryset = Movie.objects.prefetch_related('showtimes__theater').all()
    filter_backends = [SearchFilter]
    search_fields = ['title', 'description', 'genre']

    def get_queryset(self):
        qs = super().get_queryset()
        if self.action == 'list':
            qs = qs.filter(is_now_showing=True)
        return qs

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return MovieDetailSerializer
        return MovieSerializer


class TheaterViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/theaters/ — lista de salas."""
    queryset = Theater.objects.all()
    serializer_class = TheaterSerializer


class ShowtimeViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/showtimes/ — funciones. Filtra por ?movie_id=&date="""
    queryset = Showtime.objects.select_related('movie', 'theater').all()

    def get_queryset(self):
        qs = super().get_queryset()
        movie_id = self.request.query_params.get('movie_id')
        date_param = self.request.query_params.get('date')
        if movie_id:
            qs = qs.filter(movie_id=movie_id)
        if date_param:
            qs = qs.filter(start_time__date=date_param)
        return qs

    def get_serializer_class(self):
        return ShowtimeSerializer

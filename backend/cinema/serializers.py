from rest_framework import serializers
from .models import Movie, Theater, Showtime


class ShowtimeSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(source='movie.title', read_only=True)
    theater_name = serializers.CharField(source='theater.name', read_only=True)
    theater_capacity = serializers.IntegerField(source='theater.capacity', read_only=True)

    class Meta:
        model = Showtime
        fields = ['id', 'movie', 'movie_title', 'theater', 'theater_name',
                  'theater_capacity', 'start_time', 'price', 'language']


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'description', 'poster_url', 'duration_min',
                  'genre', 'rating', 'release_date', 'is_now_showing']


class MovieDetailSerializer(serializers.ModelSerializer):
    showtimes = ShowtimeSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = ['id', 'title', 'description', 'poster_url', 'duration_min',
                  'genre', 'rating', 'release_date', 'is_now_showing', 'showtimes']


class TheaterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Theater
        fields = ['id', 'name', 'capacity']

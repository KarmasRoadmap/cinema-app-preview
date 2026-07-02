"""
Comando para poblar la BD con datos de demostración.
Uso: python manage.py seed_data
"""
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from cinema.models import Movie, Theater, Showtime


class Command(BaseCommand):
    help = "Puebla la BD con 1 película, 1 sala y funciones de demo."

    def handle(self, *args, **options):
        self.stdout.write("🎬 Creando datos demo...")

        # ── 1 Película ──────────────────────────────────────────────────
        movie, created = Movie.objects.update_or_create(
            title="Interstellar",
            defaults={
                "description": (
                    "En un futuro donde la Tierra se vuelve inhabitable, "
                    "un grupo de astronautas viaja a través de un agujero de gusano "
                    "en busca de un nuevo hogar para la humanidad. Dirigida por "
                    "Christopher Nolan, una épica de ciencia ficción que explora "
                    "el amor, el tiempo y la supervivencia."
                ),
                "poster_url": "https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OGEyLWFmMjktY2FiMmZkNWIyODZiXkEyXkFqcGc@._V1_SX300.jpg",
                "duration_min": 169,
                "genre": "Sci-Fi, Drama, Adventure",
                "rating": 8.7,
                "release_date": "2014-11-07",
                "is_now_showing": True,
            },
        )
        action = "✅ Creada" if created else "♻️ Ya existía"
        self.stdout.write(f"  {action}: {movie.title} — ⭐ {movie.rating}")

        # ── 1 Sala ──────────────────────────────────────────────────────
        theater, created = Theater.objects.update_or_create(
            name="Sala 1 — Digital",
            defaults={"capacity": 100},
        )
        action = "✅ Creada" if created else "♻️ Ya existía"
        self.stdout.write(f"  {action}: {theater.name} ({theater.capacity} asientos)")

        # ── Funciones para hoy y mañana ────────────────────────────────
        today = datetime.now().date()
        showtimes_created = 0

        for day_offset in range(3):
            show_date = today + timedelta(days=day_offset)
            for hour in (15, 18, 21):
                start = datetime.combine(show_date, datetime.min.time().replace(hour=hour))
                if show_date == today and start <= datetime.now():
                    continue

                _, created = Showtime.objects.get_or_create(
                    movie=movie,
                    theater=theater,
                    start_time=start,
                    defaults={"price": 65.00, "language": "ES"},
                )
                if created:
                    showtimes_created += 1

        self.stdout.write(f"\n  🕐 {showtimes_created} funciones creadas")
        self.stdout.write(
            self.style.SUCCESS(
                f"\n🎉 ¡Listo! {movie.title} en {theater.name}\n"
                f"   Frontend: http://localhost:5173\n"
                f"   API:      http://localhost:8000/api/movies/"
            )
        )

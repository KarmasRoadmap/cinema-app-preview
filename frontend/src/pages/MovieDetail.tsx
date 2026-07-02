import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { getMovie } from "../services/api";
import type { Movie } from "../types";

const placeholderPoster =
  "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='450' fill='%2316213e'%3E%3Crect width='300' height='450'/%3E%3Ctext x='50%25' y='50%25' dominant-baseline='middle' text-anchor='middle' fill='%23e94560' font-size='40' font-family='sans-serif'%3E🎬%3C/text%3E%3C/svg%3E";

export default function MovieDetail() {
  const { id } = useParams<{ id: string }>();
  const [movie, setMovie] = useState<Movie | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!id) return;
    const movieId = parseInt(id, 10);
    setLoading(true);
    getMovie(movieId)
      .then((data) => setMovie(data))
      .catch((err) =>
        setError(err instanceof Error ? err.message : "Error al cargar película")
      )
      .finally(() => setLoading(false));
  }, [id]);

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-accent" role="status">
          <span className="visually-hidden">Cargando...</span>
        </div>
      </div>
    );
  }

  if (error || !movie) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error || "Película no encontrada"}</div>
      </div>
    );
  }

  const showtimes = movie.showtimes || [];

  return (
    <div className="container py-4">
      {/* Movie Info */}
      <div className="row g-4 mb-5">
        <div className="col-12 col-md-4 col-lg-3">
          <img
            src={movie.poster_url || placeholderPoster}
            alt={movie.title}
            className="movie-detail-poster w-100 rounded"
            onError={(e) => {
              (e.target as HTMLImageElement).src = placeholderPoster;
            }}
          />
        </div>
        <div className="col-12 col-md-8 col-lg-9">
          <h1 className="movie-detail-title">{movie.title}</h1>
          <div className="movie-detail-meta mb-3">
            <span className="badge genre-badge me-2">{movie.genre}</span>
            <span className="star me-2">★ {movie.rating.toFixed(1)}</span>
            <span className="me-2">⏱ {movie.duration_min} min</span>
            {movie.is_now_showing && (
              <span className="badge bg-success ms-1">En cartelera</span>
            )}
          </div>
          <p className="movie-description">{movie.description}</p>
          {movie.release_date && (
            <p className="text-secondary small">
              Estreno: {new Date(movie.release_date).toLocaleDateString("es-MX")}
            </p>
          )}
        </div>
      </div>

      {/* Showtimes */}
      {showtimes.length > 0 && (
        <>
          <h3 className="section-title mb-3">Funciones disponibles</h3>
          <div className="showtime-list">
            {showtimes.map((st) => (
              <div key={st.id} className="showtime-item">
                <div className="row align-items-center">
                  <div className="col-4 col-md-3">
                    <div className="showtime-time">
                      {new Date(st.start_time).toLocaleTimeString("es-MX", {
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </div>
                    <div className="showtime-label">Horario</div>
                  </div>
                  <div className="col-4 col-md-3">
                    <div className="showtime-value">
                      {st.theater_name || `Sala ${st.theater}`}
                    </div>
                    <div className="showtime-label">Sala</div>
                  </div>
                  <div className="col-4 col-md-3">
                    <div className="showtime-value">{st.language}</div>
                    <div className="showtime-label">Idioma</div>
                  </div>
                  <div className="col-12 col-md-3 text-md-end mt-2 mt-md-0">
                    <span className="showtime-price">
                      ${Number(st.price).toFixed(2)}
                    </span>
                    <span className="showtime-label d-block">MXN</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </>
      )}

      {showtimes.length === 0 && (
        <div className="alert alert-secondary text-center">
          No hay funciones disponibles para esta película.
        </div>
      )}
    </div>
  );
}

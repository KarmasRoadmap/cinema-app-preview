# Cinema App — Preview

Versión recortada de [cinema-app](https://github.com/KarmasRoadmap/cinema-app) para avance intermedio.

**Muestra:** 1 película (Interstellar) + 1 sala + funciones.

## Stack

- **Backend:** Django 5 + DRF + PostgreSQL
- **Frontend:** React 19 + TypeScript + Vite + Bootstrap 5

## Quick Start

```bash
docker compose up --build
```

- Frontend: http://localhost:5174
- API: http://localhost:8001/api/movies/

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/movies/` | Películas en cartelera |
| GET | `/api/movies/:id/` | Detalle con showtimes |
| GET | `/api/theaters/` | Salas |
| GET | `/api/showtimes/` | Funciones (filtra `?movie_id=&date=`) |

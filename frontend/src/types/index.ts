export interface Movie {
  id: number;
  title: string;
  description: string;
  poster_url: string;
  duration_min: number;
  genre: string;
  rating: number;
  release_date: string;
  is_now_showing: boolean;
  showtimes?: Showtime[];
}

export interface Theater {
  id: number;
  name: string;
  capacity: number;
}

export interface Showtime {
  id: number;
  movie: number;
  movie_title?: string;
  theater: number;
  theater_name?: string;
  theater_capacity?: number;
  start_time: string;
  price: number;
  language: string;
}

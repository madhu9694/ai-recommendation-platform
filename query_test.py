
from app.database.connection import SessionLocal
from app.models import Movie, Rating

session = SessionLocal()

try:
    # Find first 10 movies
    movies = session.query(Movie).limit(10).all()

    print("\nFIRST 10 MOVIES")

    for movie in movies:
        print(movie.movie_id, movie.title, movie.genres)

    # Find highly rated movies
    print("\nHIGHLY RATED MOVIES")

    results = (
        session.query(Movie.title, Rating.rating)
        .join(Rating, Movie.movie_id == Rating.movie_id)
        .filter(Rating.rating >= 4.5)
        .limit(10)
        .all()
    )

    for title, rating in results:
        print(title, rating)

finally:
    session.close()

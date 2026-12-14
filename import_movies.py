
import csv
from datetime import datetime

from app.database.connection import SessionLocal
from app.models import Movie

# MovieLens dataset location
FILE_PATH = "data/ml-100k/ml-100k/u.item"

# MovieLens genre order
genre_names = [
    "unknown", "Action", "Adventure", "Animation",
    "Children's", "Comedy", "Crime", "Documentary",
    "Drama", "Fantasy", "Film-Noir", "Horror",
    "Musical", "Mystery", "Romance", "Sci-Fi",
    "Thriller", "War", "Western"
]

session = SessionLocal()

try:
    # Find existing movie IDs to avoid duplicates
    existing_ids = {
        row[0] for row in session.query(Movie.movie_id).all()
    }

    movies_to_add = []

    with open(FILE_PATH, "r", encoding="latin-1") as file:

        reader = csv.reader(file, delimiter="|")

        for row in reader:

            movie_id = int(row[0])

            if movie_id in existing_ids:
                continue

            title = row[1]

            # Convert release date into year
            release_year = None

            if row[2]:
                release_year = datetime.strptime(
                    row[2], "%d-%b-%Y"
                ).year

            # Extract genres with value 1
            genres = [
                genre_names[i]
                for i, value in enumerate(row[5:24])
                if value == "1"
            ]

            movie = Movie(
                movie_id=movie_id,
                title=title,
                release_year=release_year,
                genres=genres
            )

            movies_to_add.append(movie)

            # Insert in batches
            if len(movies_to_add) >= 500:
                session.add_all(movies_to_add)
                session.commit()
                movies_to_add.clear()

    # Insert remaining movies
    if movies_to_add:
        session.add_all(movies_to_add)
        session.commit()

    print("Movie import completed!")

    print(
        "Total movies in database:",
        session.query(Movie).count()
    )

except Exception as e:
    session.rollback()
    print("Import failed:", e)

finally:
    session.close()

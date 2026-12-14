
from app.database.connection import SessionLocal
from app.models import User

session = SessionLocal()

try:
    existing_ids = {
        row[0]
        for row in session.query(User.movielens_user_id).all()
    }

    users_to_add = []

    for ml_user_id in range(1, 944):

        if ml_user_id in existing_ids:
            continue

        user = User(
            name=f"MovieLens User {ml_user_id}",
            movielens_user_id=ml_user_id
        )

        users_to_add.append(user)

    session.add_all(users_to_add)
    session.commit()

    print("Users imported successfully!")
    print("Total users:", session.query(User).count())

except Exception as e:
    session.rollback()
    print("Error:", e)

finally:
    session.close()


import csv
from datetime import datetime

from app.database.connection import SessionLocal
from app.models import User, Movie, Rating

FILE_PATH = "data/ml-100k/ml-100k/u.data"

session = SessionLocal()

try:
    # Map MovieLens user IDs to our database user IDs
    user_mapping = {
        ml_id: user_id
        for user_id, ml_id in session.query(
            User.user_id,
            User.movielens_user_id
        ).all()
    }

    # Get existing movie IDs
    movie_ids = {
        row[0]
        for row in session.query(Movie.movie_id).all()
    }

    # Avoid duplicate ratings
    existing_ratings = {
        (user_id, movie_id)
        for user_id, movie_id in session.query(
            Rating.user_id,
            Rating.movie_id
        ).all()
    }

    ratings_to_add = []

    with open(FILE_PATH, "r") as file:

        reader = csv.reader(file, delimiter="\t")

        for row in reader:

            ml_user_id = int(row[0])
            movie_id = int(row[1])
            rating_value = float(row[2])
            timestamp = int(row[3])

            # Find corresponding database user
            db_user_id = user_mapping.get(ml_user_id)

            if db_user_id is None:
                continue

            if movie_id not in movie_ids:
                continue

            if (db_user_id, movie_id) in existing_ratings:
                continue

            rated_at = datetime.fromtimestamp(timestamp)

            rating = Rating(
                user_id=db_user_id,
                movie_id=movie_id,
                rating=rating_value,
                rated_at=rated_at
            )

            ratings_to_add.append(rating)

            if len(ratings_to_add) >= 2000:
                session.add_all(ratings_to_add)
                session.commit()
                ratings_to_add.clear()

    if ratings_to_add:
        session.add_all(ratings_to_add)
        session.commit()

    print("Ratings imported successfully!")
    print("Total ratings:", session.query(Rating).count())

except Exception as e:
    session.rollback()
    print("Error:", e)

finally:
    session.close()

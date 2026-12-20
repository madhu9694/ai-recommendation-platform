
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.models import Rating, Movie, User
from app.schemas.rating import RatingCreate, RatingResponse
from app.routes.auth import get_current_user

router = APIRouter(
    tags=["Ratings"]
)


# POST a rating
@router.post(
    "/ratings",
    response_model=RatingResponse,
    status_code=201
)
def create_rating(
    rating_data: RatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Check whether movie exists
    movie = db.query(Movie).filter(
        Movie.movie_id == rating_data.movie_id
    ).first()

    if movie is None:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    # Check whether user already rated this movie
    existing_rating = db.query(Rating).filter(
        Rating.user_id == current_user.user_id,
        Rating.movie_id == rating_data.movie_id
    ).first()

    if existing_rating:
        raise HTTPException(
            status_code=409,
            detail="You have already rated this movie"
        )

    # Create new rating
    new_rating = Rating(
        user_id=current_user.user_id,
        movie_id=rating_data.movie_id,
        rating=rating_data.rating
    )

    # Save to database
    try:
        db.add(new_rating)
        db.commit()
        db.refresh(new_rating)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Rating already exists"
        )

    return new_rating


# GET ratings of the currently logged-in user
@router.get(
    "/users/me/ratings",
    response_model=list[RatingResponse]
)
def get_my_ratings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    ratings = db.query(Rating).filter(
        Rating.user_id == current_user.user_id
    ).all()

    return ratings


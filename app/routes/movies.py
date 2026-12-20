
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models import Movie
from app.schemas.movie import MovieResponse

router = APIRouter(
    prefix="/movies",
    tags=["Movies"]
)


# GET all movies with pagination
@router.get("", response_model=list[MovieResponse])
def get_movies(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):

    movies = db.query(Movie).offset(skip).limit(limit).all()

    return movies

@router.get("/search", response_model=list[MovieResponse])
def search_movies(
    title: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):

    movies = db.query(Movie).filter(
        Movie.title.ilike(f"%{title}%")
    ).limit(50).all()

    return movies



# GET movie by ID
@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(
    movie_id: int,
    db: Session = Depends(get_db)
):

    movie = db.query(Movie).filter(
        Movie.movie_id == movie_id
    ).first()

    if movie is None:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return movie


# GET search movies by title
@router.get("/search", response_model=list[MovieResponse])
def search_movies(
    title: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):

    movies = db.query(Movie).filter(
        Movie.title.ilike(f"%{title}%")
    ).limit(50).all()

    return movies



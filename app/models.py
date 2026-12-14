
from sqlalchemy import (
    Column, Integer, BigInteger, String, Text,
    DateTime, ForeignKey, Numeric, CheckConstraint,
    UniqueConstraint, Index, ARRAY, text
)
from sqlalchemy.orm import relationship

from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))
    email = Column(String(255), unique=True)
    password_hash = Column(Text)
    movielens_user_id = Column(Integer, unique=True)
    created_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    ratings = relationship("Rating", back_populates="user")
    interactions = relationship(
        "UserInteraction",
        back_populates="user"
    )


class Movie(Base):
    __tablename__ = "movies"

    movie_id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    release_year = Column(Integer)
    genres = Column(ARRAY(Text))
    created_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    ratings = relationship("Rating", back_populates="movie")
    interactions = relationship(
        "UserInteraction",
        back_populates="movie"
    )


class Rating(Base):
    __tablename__ = "ratings"

    rating_id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False
    )

    movie_id = Column(
        Integer,
        ForeignKey("movies.movie_id", ondelete="CASCADE"),
        nullable=False
    )

    rating = Column(Numeric(2, 1), nullable=False)

    rated_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    __table_args__ = (
        CheckConstraint(
            "rating >= 0.5 AND rating <= 5.0",
            name="valid_rating"
        ),
        UniqueConstraint(
            "user_id",
            "movie_id",
            name="unique_user_movie_rating"
        ),
    )

    user = relationship("User", back_populates="ratings")
    movie = relationship("Movie", back_populates="ratings")


class UserInteraction(Base):
    __tablename__ = "userinteractions"

    interaction_id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False
    )

    movie_id = Column(
        Integer,
        ForeignKey("movies.movie_id", ondelete="CASCADE"),
        nullable=False
    )

    interaction_type = Column(String(30), nullable=False)

    interacted_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    __table_args__ = (
        CheckConstraint(
            "interaction_type IN "
            "('view', 'click', 'watch', 'watchlist', 'like')",
            name="valid_interaction"
        ),
        Index("idx_interactions_user", "user_id"),
        Index("idx_interactions_movie", "movie_id"),
    )

    user = relationship("User", back_populates="interactions")
    movie = relationship("Movie", back_populates="interactions")

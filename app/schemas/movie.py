
from pydantic import BaseModel, ConfigDict
from typing import Optional


class MovieResponse(BaseModel):
    movie_id: int
    title: str
    release_year: Optional[int] = None
    genres: Optional[list[str]] = None

    model_config = ConfigDict(from_attributes=True)

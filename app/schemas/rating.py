
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal
from datetime import datetime


# Data received from the user
class RatingCreate(BaseModel):
    movie_id: int
    rating: Decimal = Field(
        ...,
        ge=0.5,
        le=5.0,
        max_digits=2,
        decimal_places=1
    )


# Data returned by the API
class RatingResponse(BaseModel):
    rating_id: int
    movie_id: int
    rating: Decimal
    rated_at: datetime

    model_config = ConfigDict(from_attributes=True)

from datetime import datetime
import uuid

from pydantic import BaseModel, ConfigDict, Field

from app.models.trek import TrekLevel



class TrekRouteCreate(BaseModel):
    name            : str = Field(min_length=1, max_length=150)
    location        : str = Field(min_length=1, max_length=150)
    difficulty      : TrekLevel 
    description     : str = Field(min_length=1,  max_digits=5000)
    duration_days   : int = Field(gt=0, le=365)

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)



class TrekRouteUpdate(BaseModel):
    name            : str | None        = Field(default=None, min_length=1, max_length=150)
    location        : str | None        = Field(default=None, min_length=1, max_length=150)
    difficulty      : TrekLevel | None  = None
    description     : str | None        = Field(default=None, min_length=1, max_length=5000)
    duration_days   : int | None        = Field(default=None,  gt=0, le=365)

    model_config = ConfigDict(extra="forbid")



class TrekRouteResponse(BaseModel):
    id              : uuid.UUID
    name            : str
    location        : str
    difficulty      : TrekLevel
    description     : str
    duration_days   : str
    created_at      : datetime
    updated_at      : datetime

    model_config = ConfigDict(from_attributes=True)



class TrekRoutePagination(BaseModel):
    name        : str | None = None
    difficulty  : str | None = None
    location    : str | None = None
    page        : int = 1
    limit       : int = 5


class TrekPaginateResponse(BaseModel):
    items   : list[TrekRouteResponse]
    total   : int
    page    : int
    limit   : int
    pages   : int


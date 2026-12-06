from datetime import date, datetime
import uuid

from pydantic import BaseModel, ConfigDict, Field
from pydantic import BaseModel, model_validator

from app.models.trek import Status


class TrekCreate(BaseModel):
    route_id: uuid.UUID
    start_date: date
    end_date: date
    capacity: int = Field(ge=0)
    status: Status = Status.PENDING

    model_config = ConfigDict(extra="forbid")

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.start_date < date.today():
             raise ValueError("Date cannot be in the past")
        if self.start_date > self.end_date:
                    raise ValueError("start_date cannot be greate than the end_date")
        return self

    




class TrekUpdate(BaseModel):
    start_date: date | None = None
    end_date: date | None = None
    capacity: int | None = Field(default=None, ge=0)
    status : Status | None = None

    @model_validator(mode="after")
    def validate_date_range(self) -> "TrekUpdate":
        if self.start_date is not None and self.end_date is not None:
            if self.start_date > self.end_date:
                raise ValueError("start_date cannot be greate than the end_date")
        return self



class TrekResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    route_id: uuid.UUID
    start_date: date
    end_date: date
    capacity: int
    status: Status
    created_at: datetime
    updated_at: datetime
from datetime import datetime
import uuid

from pydantic import BaseModel



class StaffAssignmentCreate(BaseModel):
    trek_id: uuid.UUID
    staff_id: uuid.UUID


class StaffAssignmentResponse(BaseModel):
    id: uuid.UUID
    trek_id: uuid.UUID
    staff_id: uuid.UUID
    assigned_at: datetime
from datetime import datetime
import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth.dependencies import require_admin
from backend.app.core.engine import get_db
from backend.app.services.admin.staff_assign import Service_AssignStaff, Service_AssignedStaff_detail, Service_RemoveAssign, service_assigned_treks


staff_assign_router =  APIRouter(
    prefix="/admin/treks", 
    tags=["Staff Assign"]
    )


# response model
class StaffAssignResponse(BaseModel):
    id: uuid.UUID
    trek_id: uuid.UUID
    staff_id:  uuid.UUID
    assigned_at: datetime

    

# assign staff
@staff_assign_router.post(
    "/{trek_id}/staff",
    response_model=StaffAssignResponse,
    dependencies=[Depends(require_admin)]
)
async def assign_staff(
    trek_id: str,
    staff_id: str,
    session: AsyncSession = Depends(get_db)
):

    assigned = await  Service_AssignStaff(trek_id, staff_id, session)

    return assigned



# view assigned staff
@staff_assign_router.get(
    "/{trek_id}/staff",
    dependencies=[Depends(require_admin)]
)
async def view_assigned_staff(trek_id: str, session: AsyncSession = Depends(get_db)):

    assigned_staff = await Service_AssignedStaff_detail(trek_id, session)

    return assigned_staff





# remove assignment
@staff_assign_router.delete(
    "/{trek_id}/staff/{staff_id}",
    dependencies=[Depends(require_admin)]
)
async def remove_assignment(
    trek_id: str,
    staff_id: str,
    session: AsyncSession =  Depends(get_db)
):

    removed_assignment =  await Service_RemoveAssign(trek_id, staff_id, session)

    if removed_assignment:
        return {"status": "Assignment removed successfully"}







# view staff's assigned treks
@staff_assign_router.get(
    "/staff/{staff_id}/treks",
    response_model=list[StaffAssignResponse],
    dependencies=[Depends(require_admin)]
)
async def assigned_treks(
    staff_id: str,
    session: AsyncSession = Depends(get_db)
):

    treks = await service_assigned_treks(
        staff_id,
        session
    )

    return treks

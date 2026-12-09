import uuid

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.repositories.admin.staff import Repo_StaffDetail
from backend.app.repositories.admin.staff_assign import Repo_RemoveAssign, Repo_StaffAssign, Repo_staffAssigned, repo_assigned_treks
from backend.app.repositories.admin.treks import Repo_TrekById


async def Service_AssignStaff(trek_id:str , staff_id: str, session: AsyncSession):

    try:
        trek_uuid = uuid.UUID(trek_id)
        staff_uuid = uuid.UUID(staff_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid ID format")


    trek_exist = await Repo_TrekById(trek_uuid=trek_uuid, session=session)
    if not trek_exist:
        raise HTTPException(status_code=404, detail="No trek exist by this trek ID")

    staff_exist = await Repo_StaffDetail(staff_id=staff_uuid, session=session)
    if not staff_exist:
        raise HTTPException(status_code=404, detail="No staff exist by this staff ID")


    assign_staff = await Repo_StaffAssign(trek_uuid, staff_uuid, session)

    return assign_staff






async def Service_AssignedStaff_detail(trek_id: str, session: AsyncSession):
    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid ID format")


    trek_exist = await Repo_TrekById(trek_uuid=trek_uuid, session=session)
    if not trek_exist:
        raise HTTPException(status_code=404, detail="No trek exist by this trek ID")


    staffs_assigned = await Repo_staffAssigned(trek_uuid, session)

    return staffs_assigned






async def  Service_RemoveAssign(trek_id: str, staff_id: str, session:AsyncSession):
    try:
        trek_uuid = uuid.UUID(trek_id)
        staff_uuid  = uuid.UUID(staff_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid ID format")


    remove_assign  = await  Repo_RemoveAssign(trek_uuid, staff_uuid, session)

    if remove_assign:
        return True
    return False





# staff's assigned treks
async def service_assigned_treks(
        staff_id: str,
        session: AsyncSession
    ):

    try:
        staff_uuid  = uuid.UUID(staff_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    staff_exist = await Repo_StaffDetail(staff_id=staff_uuid, session=session)
    if not staff_exist:
        raise HTTPException(
            status_code=404, 
            detail="No staff exist by this staff ID"
            )


    assigned_treks = await repo_assigned_treks(staff_uuid, session)

    return assigned_treks

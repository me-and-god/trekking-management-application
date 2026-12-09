from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.staff import StaffRegister, StaffResponse, StaffUpdate
from app.core.engine import get_db
from app.services.admin.staff import Service_CreateStaff, Service_ListStaff, Service_StaffDetail, Service_StatusChange, Service_UpdateStaff
from core.auth.dependencies import require_admin

staff_profile_router = APIRouter(
    prefix="/admin/staff", 
    tags=["staff Profiles"]
    )


# register new staff
@staff_profile_router.post(
    "/",
    dependencies=[Depends(require_admin)],
    response_model=StaffResponse
)
async def create_staff(
    StaffData: StaffRegister,
    session: AsyncSession = Depends(get_db)
):

    New_staff = await Service_CreateStaff(StaffData, session)

    return New_staff



# list all staff
@staff_profile_router.get(
    "/",
    dependencies=[Depends(require_admin)],
    response_model=list[StaffResponse]
)
async def listStaff(session: AsyncSession):

    all_staff = await Service_ListStaff(session)

    return all_staff





# view staff
@staff_profile_router.get(
    "/{staff_id}",
    response_model=StaffResponse,
    dependencies=[Depends(require_admin)]
)
async def ViweStaff(
    staff_id: str,
    session: AsyncSession = Depends(get_db)
):

    staff_details = await Service_StaffDetail(staff_id, session)

    return staff_details





# update staff
@staff_profile_router.patch(
    "/{staff_id}",
    response_model=StaffResponse,
    dependencies=[Depends(require_admin)]
)
async def UpdateStaff(
    staff_id: str,
    UpdateData: StaffUpdate,
    session: AsyncSession = Depends(get_db)
):

    updated_details= await Service_UpdateStaff(staff_id, UpdateData, session)

    return updated_details





# activate/deactivate staff
@staff_profile_router.patch(
    "/{staff_id}",
    response_model=StaffResponse,
    dependencies=[Depends(require_admin)]
)
async def DeacStaff(
    staff_id:  str,
    session: AsyncSession = Depends(get_db)
):

    status_change = await Service_StatusChange(
        staff_id,
        session
    )

    return status_change
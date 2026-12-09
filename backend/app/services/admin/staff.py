import uuid

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.admin.staff import Repo_AllStaff, Repo_StaffDetail, Repo_StatusChange, Repo_UpdateStaff
from app.repositories.user_repository import userCheck, userRegister
from app.schemas.staff import StaffRegister, StaffUpdate


# register new staff
async def Service_CreateStaff(
        StaffData: StaffRegister, 
        session: AsyncSession
        ):

    exist =  await userCheck(
        email=StaffData.email, 
        session=session
        )
    if exist:
        raise HTTPException(
            status_code=404, 
            detail="Email already exist for an user, try another email"
            )

    new_staff = await userRegister(
        UserData=StaffData, 
        session=session
        )

    return new_staff




# list all staffs
async def Service_ListStaff(session: AsyncSession):

    all_staff = await Repo_AllStaff(session)

    if len(all_staff) == 0:
        raise HTTPException(
            status_code=201, 
            detail="No staff is register till now"
            )

    return all_staff




# view staff details
async def Service_StaffDetail(
        staff_id: str, 
        session: AsyncSession
        ):
    try: 
        staff_uuid = uuid.UUID(staff_id)
    except ValueError:
        raise HTTPException(
            status_code=400, 
            detail="Invalid id format"
            )


    staff_details = await Repo_StaffDetail(staff_uuid, session)

    if not staff_details:
        raise HTTPException(
            status_code=404, 
            detail="There is no staff with this ID"
            )

    return staff_details




# update staff 
async def Service_UpdateStaff(staff_id: str, UpdateData: StaffUpdate, session: AsyncSession):
    try: 
        staff_uuid = uuid.UUID(staff_id)
    except ValueError:
        raise HTTPException(
            status_code=400, 
            detail="Invalid id format"
            )


    updated_staff =  await Repo_UpdateStaff(staff_uuid, UpdateData, session)

    return updated_staff



# status change staff
async def Service_StatusChange(
        staff_id: str,
        session: AsyncSession
    ):

    try: 
        staff_uuid = uuid.UUID(staff_id)
    except ValueError:
        raise HTTPException(
            status_code=400, 
            detail="Invalid id format"
            )

    staff_check = await Repo_StaffDetail(staff_uuid, session)
    if not staff_check:
        raise HTTPException(status_code=404, detail="No staff using this Id")


    status_change = await Repo_StatusChange(staff_uuid, session)    

    return status_change
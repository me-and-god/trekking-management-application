import uuid

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import  AsyncSession

from app.models.user import User, UserRole
from app.schemas.staff import StaffUpdate


async def Repo_AllStaff(session: AsyncSession):

    stmt = select(User).where(User.role == UserRole.STAFF)
    result = await session.execute(stmt)

    return result.scalars().all()






async def Repo_StaffDetail(staff_id: uuid.UUID, session: AsyncSession):

    stmt = select(User).where(
        User.id == staff_id
    )

    result= await session.execute(stmt)

    return result.scalar_one_or_none()





async def Repo_UpdateStaff(staff_id: uuid.UUID,UpdateData: StaffUpdate, session: AsyncSession):

    stmt = (
        update(User)
        .where(
            User.id == staff_id
        )
        .values(UpdateData.model_dump(exclude_unset=True))
        .returning(User)
    )


    async with session.begin():
        try:
            result = await session.execute(stmt)
            return result.scalar_one()
        except HTTPException:
            raise





async def Repo_StatusChange(staff_id: uuid.UUID,session: AsyncSession):

    stmt = (
        update(User)
        .where(
            User.id == staff_id
        )
        .values(
            is_active=~User.is_active
        )
        .returning(User)
    )


    async with session.begin():
        try:
            result = await session.execute(stmt)
            return result.scalar_one()
        except HTTPException:
            raise





import uuid

from fastapi import HTTPException
from sqlalchemy import and_, delete, insert, select, update
from sqlalchemy.ext.asyncio import  AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from backend.app.models.trek import TrekStaffAssignment




# assign staff
async def Repo_StaffAssign(trek_uuid: uuid.UUID, staff_uuid: uuid.UUID, session:AsyncSession):

    stmt = (
            insert(TrekStaffAssignment)
            .values(
            trek_id = trek_uuid,
            staff_uuid = staff_uuid
            )
            .returning(TrekStaffAssignment)
        )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            return result.scalar_one()
        except HTTPException:
            raise






# staff assigned
async def Repo_staffAssigned(trek_uuid: uuid.UUID, session: AsyncSession):

    stmt = select(TrekStaffAssignment.staff_id).where(
        TrekStaffAssignment.trek_id == trek_uuid
    )

    result = await session.execute(stmt)
    return result.scalars().all()




# delete assign
async def Repo_RemoveAssign(
    trek_uuid: uuid.UUID,
    staff_uuid: uuid.UUID,
    session: AsyncSession,
) -> bool:
    stmt = (
        delete(TrekStaffAssignment)
        .where(
            and_(
                TrekStaffAssignment.trek_id == trek_uuid,
                TrekStaffAssignment.staff_id == staff_uuid,
            )
        )
        .returning(TrekStaffAssignment.trek_id)
    )

    try:
        async with session.begin():
            result = await session.execute(stmt)
            deleted_id = result.scalar_one_or_none()
            return deleted_id is not None
    except SQLAlchemyError as e:
        # Log the error here if needed
        raise e






async def repo_assigned_treks(
        staff_uuid:uuid.UUID, 
        session:  AsyncSession
        ):

    stmt = (
        select(TrekStaffAssignment)
        .where(
            TrekStaffAssignment.staff_id == staff_uuid
        )
    )

    result = await session.execute(stmt)

    return result.scalars().all()

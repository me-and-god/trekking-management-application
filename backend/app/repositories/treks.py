

from datetime import date
import uuid

from fastapi import HTTPException
from sqlalchemy import delete, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.trek import Trek
from app.schemas.treks import TrekCreate, TrekUpdate



# check if already trek exist
async def Repo_CheckTrek(start_date: date, end_date:date, session: AsyncSession):

    stmt = select(Trek.id).where(
        Trek.start_date == start_date,
        Trek.end_date == end_date
    )

    result = await session.execute(stmt)
    return result.scalar_one_or_none()




# create new trek
async def Repo_TrekCreate(TrekData: TrekCreate, session: AsyncSession):
    trek = Trek(**TrekData.model_dump())

    async with session.begin():
        try:
            await session.commit()
            await session.refresh(trek)

            return trek
        
        except HTTPException:
            raise




# treklist
async def Repo_TrekList(session: AsyncSession):
    stmt = select(Trek)
    return (await session.execute(stmt)).scalars()





# get trek details
async def Repo_TrekById(trek_uuid: uuid.UUID,  session: AsyncSession):

    stmt = select(Trek).where(
        Trek.id == trek_uuid
    )

    result  = await session.execute(stmt)

    return result.scalar_one_or_none()






# update trek
async def Repo_TrekUpdate( 
        trek_uuid: uuid.UUID, 
        TrekData: TrekUpdate, 
        session: AsyncSession
        ):

    stmt = (
        update(Trek)
        .where(Trek.id == trek_uuid)
        .values(TrekData.model_dump(exclude_unset=True))
        .returning(Trek)
    )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            return  result.scalar_one()
        except HTTPException:
            raise





# delete trek
async def Repo_TrekDelete(trek_uuid: uuid.UUID,  session: AsyncSession):

    stmt = delete(Trek).where(Trek.id == trek_uuid).returning(Trek)

    async with session.begin():
        try:
            result = await session.execute(stmt)
            return result.scalar_one_or_none()
        except HTTPException:
            raise


        
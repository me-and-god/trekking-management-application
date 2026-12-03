import uuid

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.trek import TrekRoute
from app.schemas.trek_route import TrekRouteCreate



# check route if already exists
async def Repo_TrekCheck(TrekData, session):
    stmt = select(TrekRoute).where(
        TrekRoute.name.ilike(TrekData.name),
        TrekData.location.ilike(TrekData.location)
    )

    result = await session.execute(stmt)

    return result.scalar_one_or_none()




# create new trek route
async def Repo_createRoute(TrekData: TrekRouteCreate, session: AsyncSession):

    route = TrekRoute(**TrekData.model_dump())
    session.add(route)

    await session.commit()
    await session.refresh(route)

    return route




# get all routes
async def Repo_AllRoutes(session: AsyncSession):

    stmt = select(TrekRoute)
    result = await session.execute(stmt)
    return result.scalars()




# get  route by id
async def Repo_GetRouteById(route_id, session:AsyncSession):
    stmt = select(TrekRoute).where(
        TrekRoute.id == uuid.UUID(route_id)
    )
    result = await session.execute(stmt)

    return result.scalar_one_or_none()




# update route by id
async def Repo_UpdateRoute(route_id, UpdateData, session):

    clean_data = {k: v for k,v in UpdateData.items() if v not in (None, "")}

    stmt = (
        update(TrekRoute)
        .where(TrekRoute.id == uuid.UUID(route_id))
        .values(**clean_data)
        .returning(TrekRoute)
    )

    result = await session.exeute(stmt)
    return result.scalar()


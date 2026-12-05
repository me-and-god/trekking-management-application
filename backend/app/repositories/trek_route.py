import math
import uuid
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.trek import TrekRoute
from app.schemas.trek_route import TrekRouteCreate, TrekRoutePagination, TrekRouteUpdate



# check route if already exists
async def Repo_TrekRouteCheck(TrekName: str, TrekLocation: str, session):
    stmt = select(TrekRoute).where(
        TrekRoute.name.ilike(TrekName),
        TrekRoute.location.ilike(TrekLocation)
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
async def Repo_GetRouteById(route_id:uuid.UUID , session:AsyncSession):

    stmt = select(TrekRoute).where(
        TrekRoute.id == route_id
    )
    result = await session.execute(stmt)

    return result.scalar_one_or_none()




# update route by id
async def Repo_UpdateRoute(route_id:uuid.UUID, UpdateData:TrekRouteUpdate, session: AsyncSession):
    
    stmt = (
        update(TrekRoute)
        .where(TrekRoute.id == route_id)
        .values(UpdateData.model_dump(exclude_unset=True))
        .returning(TrekRoute)
    )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            return result.scalar()
        except HTTPException:
            raise

        except SQLAlchemyError as e:
            raise HTTPException(status_code=404, detail="something went wrong while updating, pls try again")

        





# delete route by id
async def Repo_DeleteRoute(route_id:str , session: AsyncSession):

    try: 
        route_uuid = uuid.UUID(str(route_id))
    except ValueError:
        raise HTTPException(status_code=404, detail="Invalid route_id format for UUID")

    stmt = delete(TrekRoute).where(
        TrekRoute.id == route_uuid
    ).returning(TrekRoute.id)

    async with session.begin():
            result = await session.execute(stmt)
            return result.scalar_one_or_none() is not None
        





# paginate routes
async def Repo_PaginateRoute(filters: list, PaginationData: TrekRoutePagination, session: AsyncSession):

    # count the total matching items
    count_items = select(func.count(TrekRoute.id)).where(*filters)
    total = (await session.execute(count_items)).scalar_one()


    # fetch the paginated rows
    offset = (PaginationData.page - 1) * PaginationData.limit

    stmt = (
        select(TrekRoute)
        .where(*filters)
        .order_by(TrekRoute.created_at.desc())
        .offset(offset)
        .limit(PaginationData.limit)
    )
    result = await session.execute(stmt)

    items = result.scalars().all()

    return {
        "items": items,
        "total": total,
        "page": PaginationData.page,
        "limit": PaginationData.limit,
        "pages": math.ceil(total / PaginationData.limit) if total > 0 else 0,
    }




import uuid

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.repositories.admin.trek_route import Repo_GetRouteById, Repo_PaginateRoute,  Repo_TrekRouteCheck, Repo_UpdateRoute, Repo_createRoute
from app.schemas.trek_route import TrekRouteCreate, TrekRoutePagination, TrekRouteUpdate
from app.models.trek import TrekRoute


# create new trek route
async def Service_createRoute(TrekData: TrekRouteCreate, session: AsyncSession):

    exist = await Repo_TrekRouteCheck(
        TrekName=TrekRouteCreate.name, 
        TrekLocation=TrekRouteCreate.location, 
        session=session
        )
    if exist:
        raise HTTPException(status_code=409, detail="A trek route with this name and location already exist")
    
    route = await Repo_createRoute(TrekData, session)

    return route




# get route by id
async def Service_GetRouteById(route_id: str, session: AsyncSession):
    try: 
        route_uuid = uuid.UUID(str(route_id))
    except ValueError:
        raise HTTPException(status_code=404, detail="Invalid route_id format for UUID")

    route = await Repo_GetRouteById(route_id=route_uuid, session=session)

    if not route:
        raise HTTPException(status_code=400, detail="No route by this id")

    return route




# update route by id
async def Service_UpdateRoute(route_id: str, UpdateData: TrekRouteUpdate, session: AsyncSession):

    try: 
        route_uuid = uuid.UUID(str(route_id))
    except ValueError:
        raise HTTPException(status_code=404, detail="Invalid route_id format for UUID")


    updated_route = await Repo_UpdateRoute(
        route_id=route_uuid,
        UpdateData=UpdateData,
        session=session
    )


    return updated_route




async def Service_Pagination(PaginationData: TrekRoutePagination, session: AsyncSession):
    
    filters = []

    if PaginationData.name:
        filters.append(TrekRoute.name.ilike(f"%{PaginationData.name}%"))

    if PaginationData.location:
        filters.append(TrekRoute.location.ilike(f"%{PaginationData.location}%"))

    if PaginationData.difficulty:
        filters.append(TrekRoute.difficulty == PaginationData.difficulty)


    paginate_items = await  Repo_PaginateRoute(
        filters=filters, 
        PaginationData=PaginationData, 
        session=session)

    return paginate_items
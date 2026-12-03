
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.trek_repo import Repo_TrekCheck, Repo_createRoute
from app.schemas.trek_route import TrekRouteCreate


# create new trek route
async def Service_createRoute(TrekData: TrekRouteCreate, session: AsyncSession):

    exist = await Repo_TrekCheck(TrekData=TrekData, session=session)
    if exist:
        raise HTTPException(status_code=409, detail="A trek route with this name and location already exist")
    
    route = await Repo_createRoute(TrekData, session)

    return route

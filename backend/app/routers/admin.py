from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.trek_route import TrekRouteCreate, TrekRouteResponse, TrekRouteUpdate
from app.core.auth.o_auth import get_current_user
from app.core.engine import get_db
from app.models.user import User
from app.core.auth.dependencies import require_admin
from app.services.Trek import Service_createRoute
from app.repositories.trek_repo import Repo_AllRoutes, Repo_GetRouteById, Repo_UpdateRoute


admin_router = APIRouter(prefix="/admin", tags=["admin"])


#  """Endpoint for trek route create accessed only by admin"""
@admin_router.post(
        "/routes", 
        status_code=status.HTTP_201_CREATED,
        dependencies=[Depends(require_admin)], 
        response_model=TrekRouteResponse
        )
async def Create_route(
    TrekData: TrekRouteCreate, 
    session:AsyncSession = Depends(get_db)
    ):

    route = await Service_createRoute(TrekData, session)

    return route





# enpoint to get all the track routes
@admin_router.get(
    "/routes", 
    response_model=list[TrekRouteResponse],
    dependencies=[Depends(require_admin)]
    )
async def GetRoutes(session: AsyncSession = Depends(get_db)):
    all_routes = await Repo_AllRoutes(session=session)

    return all_routes





# get route details by route_id
@admin_router.get(
    "/routes/{route_id}",
    response_model=TrekRouteResponse,
    dependencies=[Depends(require_admin)]
    )
async  def get_route_details(
    route_id: str,
    session: AsyncSession = Depends(get_db)
):
    route = await Repo_GetRouteById(route_id, session)

    if not route:
        raise HTTPException(status_code=400, detail="No route exist by this id")

    return route






# update trek route by id
@admin_router.patch(
    "/routes/{route_id}",
    response_model=TrekRouteResponse,
    dependencies=[Depends(require_admin)]
)
async def Update_TrekRoute(
    route_id: str,
    UpdateData: TrekRouteUpdate,
    session: AsyncSession = Depends(get_db)
):

    updated_route = await Repo_UpdateRoute(route_id, UpdateData, session)
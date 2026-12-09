from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.core.engine import get_db
from backend.app.schemas.treks import TrekResponse
from app.core.auth.dependencies import require_admin
from backend.app.services.admin.trek_status import service_approve_trek, service_close_trek, service_complete_trek, service_open_trek


trek_status_router = APIRouter(
    prefix="admin/treks/{trek_id}",
    tags=["Trek Status Management"]
)


@trek_status_router.post(
    "/approve",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
)
async def approve_trek(
    trek_id: str,
    session: AsyncSession = Depends(get_db)
):

    approved_trek = await service_approve_trek(
        trek_id,
        session
    )

    return approve_trek





@trek_status_router.post(
    "/open",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
)
async def open_trek(
    trek_id: str,
    session: AsyncSession = Depends(get_db)
):

    open_trek = await service_open_trek(
        trek_id,
        session
    )

    return open_trek




@trek_status_router.post(
    "/close",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
)
async def close_trek(
    trek_id: str,
    session: AsyncSession = Depends(get_db)
):

    close_trek = await service_close_trek(
        trek_id,
        session
    )

    return close_trek







@trek_status_router.post(
    "/complete",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
)
async def complete_trek(
    trek_id: str,
    session: AsyncSession = Depends(get_db)
):

    complete_trek = await service_complete_trek(
        trek_id,
        session
    )

    return complete_trek


from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.treks import TrekCreate, TrekResponse, TrekUpdate
from app.core.auth.dependencies import require_admin
from app.core.engine import get_db
from backend.app.services.admin.treks import Service_TrekById, Service_TrekCreate, Service_TrekDelete, Service_TrekUpdate
from backend.app.repositories.admin.treks import Repo_TrekList



treks_router = APIRouter(prefix="/admin/treks", tags=["Treks"])


@treks_router.post(
    "/",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
    )
async def Trek_create(TrekData: TrekCreate, session: AsyncSession = Depends(get_db)):

    new_trek = await Service_TrekCreate(TrekData,session)

    return new_trek






# list all treks
@treks_router.get(
    "/",
    response_model=list[TrekResponse],
    dependencies=[Depends(require_admin)]
)
async def ListAllTreks(session: AsyncSession = Depends(get_db)):

    treks = await Repo_TrekList(session)





# Get  trek details using id
@treks_router.get(
    "/{trek_id}",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
)
async def GetTrekById(
    trek_id: str,
    session: AsyncSession = Depends(get_db)
):

    trek_detail = await Service_TrekById(trek_id, session)

    return trek_detail







# update trek 
@treks_router.patch(
    "/{trek_id}",
    response_model=TrekResponse,
    dependencies=[Depends(require_admin)]
)
async def TrekUpdateById(
    trek_id: str, 
    TrekData: TrekUpdate,
    session: AsyncSession = Depends(get_db)
):

    updated_trek = await Service_TrekUpdate(
        trek_id=trek_id, 
        TrekData=TrekData, 
        session=session
        )

    return updated_trek







# delete trek
@treks_router.delete(
    "/{trek_id}",
    dependencies=[Depends(require_admin)]
)
async def TrekDeleteById(trek_id: str, session: AsyncSession = Depends(get_db)):

    delete_trek = await Service_TrekDelete(trek_id, session)

    return {"Status": "Deleted successfully"} if delete_trek else {"Status":"Something went wrong"}



import uuid

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.treks import TrekCreate, TrekUpdate
from backend.app.repositories.admin.treks import Repo_CheckTrek, Repo_TrekById, Repo_TrekCreate, Repo_TrekDelete, Repo_TrekUpdate


async def Service_TrekCreate( TrekData: TrekCreate, session: AsyncSession):

    exist = await Repo_CheckTrek(
        start_date=TrekData.start_date, 
        end_date=TrekData.end_date, 
        session=session
        )
    if exist:
        raise HTTPException(
            status_code=404, 
            detail="Trek on this date already exist "
            )
    
    New_trek = await Repo_TrekCreate(
        TrekData=TrekData, 
        session=session
        )

    return New_trek






async def Service_TrekById(trek_id: str, session: AsyncSession):

    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=400,  
            detail="Invalid trek id format"
            )


    trek_detail = await Repo_TrekById(
                                    trek_uuid=trek_uuid,  
                                    session=session
                                    )

    if not trek_detail:
        raise HTTPException(
            status_code=404, 
            detail="There is no track for this Id"
            )

    return trek_detail




# update trek
async def Service_TrekUpdate(trek_id: str, TrekData: TrekUpdate, session: AsyncSession):
    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=400,  
            detail="Invalid trek id format"
            )

    exist = await Repo_TrekById(trek_uuid=trek_uuid, session=session)
    if not exist:
        raise HTTPException(status_code=404, detail="No trek avilable by this ID")

    

    updated_trek = await Repo_TrekUpdate(
        trek_uuid,
        TrekData,
        session
    )

    return updated_trek





async def Service_TrekDelete(trek_id: str, session: AsyncSession):
    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=400,  
            detail="Invalid trek id format"
            )

    exist = await Repo_TrekById(trek_uuid=trek_uuid, session=session)
    if not exist:
        raise HTTPException(status_code=404, detail="No trek avilable by this ID")


    delete_trek = await Repo_TrekDelete(trek_uuid, session)

    return True if delete_trek else False




import uuid

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.repositories.admin.trek_status import repo_approve_trek, repo_close_trek, repo_complete_trek, repo_open_trek
from backend.app.repositories.admin.treks import Repo_TrekById


async def service_approve_trek(
        trek_id: str,
        session: AsyncSession
    ):

    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Invalid Id format"
        )

    exist_trek =  await Repo_TrekById(trek_uuid, session)
    if not exist_trek:
        raise HTTPException(
            status_code=404,
            detail="No trek exist by this id"
        )

    approve_trek = await repo_approve_trek(
        trek_uuid,
        session
    )

    return approve_trek





async def service_open_trek(
        trek_id: str,
        session: AsyncSession
    ):

    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Invalid Id format"
        )

    exist_trek =  await Repo_TrekById(trek_uuid, session)
    if not exist_trek:
        raise HTTPException(
            status_code=404,
            detail="No trek exist by this id"
        )

    open_trek = await repo_open_trek(
        trek_uuid,
        session
    )

    return open_trek





async def service_close_trek(
        trek_id: str,
        session: AsyncSession
    ):

    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Invalid Id format"
        )

    exist_trek =  await Repo_TrekById(trek_uuid, session)
    if not exist_trek:
        raise HTTPException(
            status_code=404,
            detail="No trek exist by this id"
        )

    close_trek = await repo_close_trek(
        trek_uuid,
        session
    )

    return close_trek





async def service_complete_trek(
        trek_id: str,
        session: AsyncSession
    ):

    try:
        trek_uuid = uuid.UUID(trek_id)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Invalid Id format"
        )

    exist_trek =  await Repo_TrekById(trek_uuid, session)
    if not exist_trek:
        raise HTTPException(
            status_code=404,
            detail="No trek exist by this id"
        )

    complete_trek = await repo_complete_trek(
        trek_uuid,
        session
    )

    return complete_trek






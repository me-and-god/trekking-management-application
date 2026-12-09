from datetime import datetime

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

import uuid

from backend.app.models.trek import Status, Trek

# change trek status from pending to approve
async def repo_approve_trek(
        trek_uuid: uuid.UUID,
        session: AsyncSession
    ):

    stmt = (
        select(Trek)
        .where(
            Trek.id == trek_uuid
        ).with_for_update()
    )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            trek = result.scalar_one_or_none()
            if not trek:
                raise HTTPException(
                    status_code=404,
                    detail="Trek not found"
                )

            if trek.status != Status.PENDING:
                raise HTTPException(
                    status_code=401,
                    detail="Only pending trek status can be approved"
                )
            
            trek.status = Status.APPROVED
            trek.updated_at = datetime.now()
            
            await session.commit()
            await session.refresh(trek)

            return trek
        
        except SQLAlchemyError as e:
            raise e





        
# change trek status from approve to open
async def repo_open_trek(
        trek_uuid: uuid.UUID,
        session: AsyncSession
    ):

    stmt = (
        select(Trek)
        .where(
            Trek.id == trek_uuid
        ).with_for_update()
    )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            trek = result.scalar_one_or_none()
            if not trek:
                raise HTTPException(
                    status_code=404,
                    detail="Trek not found"
                )

            if trek.status != Status.APPROVED:
                raise HTTPException(
                    status_code=401,
                    detail="Only approved trek status can be opened"
                )
            
            trek.status = Status.OPEN
            trek.updated_at = datetime.now()
            
            await session.commit()
            await session.refresh(trek)

            return trek
        
        except SQLAlchemyError as e:
            raise e





        
# change trek status from open to close
async def repo_close_trek(
        trek_uuid: uuid.UUID,
        session: AsyncSession
    ):

    stmt = (
        select(Trek)
        .where(
            Trek.id == trek_uuid
        ).with_for_update()
    )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            trek = result.scalar_one_or_none()
            if not trek:
                raise HTTPException(
                    status_code=404,
                    detail="Trek not found"
                )

            if trek.status != Status.OPEN:
                raise HTTPException(
                    status_code=401,
                    detail="Only open trek status can be closed"
                )
            
            trek.status = Status.CLOSED
            trek.updated_at = datetime.now()
            
            await session.commit()
            await session.refresh(trek)

            return trek
        
        except SQLAlchemyError as e:
            raise e





        
# change trek status from close to complete
async def repo_complete_trek(
        trek_uuid: uuid.UUID,
        session: AsyncSession
    ):

    stmt = (
        select(Trek)
        .where(
            Trek.id == trek_uuid
        ).with_for_update()
    )

    async with session.begin():
        try:
            result = await session.execute(stmt)
            trek = result.scalar_one_or_none()
            if not trek:
                raise HTTPException(
                    status_code=404,
                    detail="Trek not found"
                )

            if trek.status != Status.CLOSED:
                raise HTTPException(
                    status_code=401,
                    detail="Only closed trek status can be completed"
                )
            
            trek.status = Status.COMPLETED
            trek.updated_at = datetime.now()
            
            await session.commit()
            await session.refresh(trek)

            return trek
        
        except SQLAlchemyError as e:
            raise e





        
from datetime import datetime

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.schemas.auth import TrekkerRegister
from app.core.auth.dependencies import hash_password




# to check user exist in the database
async def userCheck(email: str, session: AsyncSession):

    statement = select(User).where(User.email == email)

    result = await session.execute(statement)
    return result.scalar_one_or_none() 



# to register a new user to the database
async def userRegister(UserData, session: AsyncSession):

    hash = hash_password(UserData.password)

    user = User(
                name=UserData.name,
                email=UserData.email,
                password_hash=hash,
                role=UserData.role,
                created_at=datetime.now(),
                updated_at=datetime.now()
                )

    async with session.begin():
        try:
            session.add(user)

            await session.commit()
            await session.refresh(user)

            return user

        except HTTPException:
            raise








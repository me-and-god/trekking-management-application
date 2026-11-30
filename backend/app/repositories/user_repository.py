from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.schemas.auth import TrekkerRegister
from app.core.auth.security import hash_password



# to check user exist in the database
async def userCheck(email: str, session: AsyncSession):

    statement = select(User.id).where(User.email == email)

    result = await session.execute(statement)
    return result.scalar_one_or_none() is not None



# to register a new user to the database
async def userRegister(UserData: TrekkerRegister, session: AsyncSession):

    hash = hash_password(UserData.password)

    user = User(
                name=UserData.name,
                email=UserData.email,
                password_hash=hash,
                role=UserData.role,
                created_at=datetime.now(),
                updated_at=datetime.now()
                )

    session.add(user)

    await session.commit()
    await session.refresh(user)

    return user

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import userCheck, userRegister
from app.schemas.auth import TrekkerRegister



async def Service_UserRegister( data: TrekkerRegister , session: AsyncSession):


    # first check before the register if same email another user exists
    exist = await userCheck(email= data.email, session=session)

    if exist:
        raise HTTPException(status_code=404, detail="This email already exist, try another email")

    user = await userRegister(data, session)

    return user


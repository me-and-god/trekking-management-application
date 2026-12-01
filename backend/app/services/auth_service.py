from typing import Any, cast

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import userCheck, userRegister
from app.schemas.auth import TrekkerLogin, TrekkerRegister
from app.core.auth.security import verify_password




# service for new user register
async def Service_UserRegister( data: TrekkerRegister , session: AsyncSession):


    # first check before the register if same email another user exists
    exist = await userCheck(email= data.email, session=session)

    if exist:
        raise HTTPException(status_code=404, detail="This email already exist, try another email")

    user = await userRegister(data, session)

    return user




# service for user login
async def Service_UserLogin(Data: TrekkerLogin, session: AsyncSession):

    user = cast(Any, await userCheck(
        email=Data.email, 
        session=session)
        )

    if user is None:
        raise HTTPException(status_code=404, 
                            detail="wrong credentials, pls input valid email and password"
                            )

    validPass = verify_password(
        plain_pass=Data.password, 
        hashed_pass=user.password_hash
        )

    if not validPass:
        raise HTTPException(
            status_code=400, 
            detail="wrong email or password"
            )

    return user

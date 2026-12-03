from typing import Any, cast

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import userCheck, userRegister
from app.schemas.auth import LoginResponse, TrekkerLogin, TrekkerRegister
from app.core.auth.dependencies import verify_password
from app.core.auth.security import create_access_token





# service for new user register
async def Service_UserRegister( data: TrekkerRegister , session: AsyncSession):


    # first check before the register if same email another user exists
    exist = await userCheck(
        email= data.email, 
        session=session
        )

    if exist:
        raise HTTPException(
            status_code=404, 
            detail="This email already exist, try another email"
            )

    user = await userRegister(data, session)

    return user




# service for user login
async def Service_UserLogin(Data: TrekkerLogin, session: AsyncSession):

    # first fetch the user if exist by their email
    user = cast(Any, await userCheck(
        email=Data.email, 
        session=session)
        )

    if not user or not verify_password(
            plain_pass=Data.password, 
            hashed_pass=user.password_hash
                    ):
                raise HTTPException(
                        status_code=404, 
                        detail="wrong credentials, pls input valid email and password"
                            )


    if user.is_blacklisted or not user.is_active:
          raise HTTPException(
                status_code=403,
                detail="Account is inactive or suspended",
          )

    access_token = create_access_token(Id=str(user.id), role=user.role)
    return {
          "user": user,
          "access_token": access_token,
          "token_type": "bearer"
    }

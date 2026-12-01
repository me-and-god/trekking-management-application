from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.auth import LoginResponse, TrekkerLogin, TrekkerRegister, UserResponse
from app.core.engine import get_db
from app.services.auth_service import Service_UserLogin, Service_UserRegister

auth = APIRouter(prefix="/auth", tags=["auth"])



# new user register
@auth.post("/register", response_model=UserResponse)
async def Register(
            userData: TrekkerRegister,
            session: AsyncSession = Depends(get_db)
        ) :

        user = await Service_UserRegister(userData, session)

    
        return user



# user login
@auth.post("/login", response_model=LoginResponse)
async def Login(LoginData: TrekkerLogin,  session: AsyncSession = Depends(get_db)):

        user =  await Service_UserLogin(LoginData, session)

        return user

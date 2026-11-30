from pydantic import BaseModel, EmailStr

from app.models.user import UserRole


# signup schema for the staff
class StaffRegister(BaseModel):
    name            : str
    email           : EmailStr
    password        : str
    role            : UserRole = UserRole.STAFF



# signup schema for the trekkers
class TrekkerRegister(BaseModel):
    name            : str
    email           : EmailStr
    password        : str
    role            : UserRole = UserRole.TREKKER






class UserResponse(BaseModel):
    name: str
    email: EmailStr
    role: str
    is_active: bool
    is_blacklisted: bool

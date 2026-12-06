
# signup schema for the staff
from pydantic import BaseModel, EmailStr

from app.models.user import UserRole


# create staff
class StaffRegister(BaseModel):
    name            : str
    email           : EmailStr
    password        : str
    role            : UserRole = UserRole.STAFF



class StaffResponse(BaseModel):
    name: str
    email: str
    role: str
    is_active: str
    is_blacklisted: str



# staff update 
class StaffUpdate(BaseModel):
    name: str |  None = None
    email:  EmailStr | None = None
    is_active: bool | None = None
    is_blacklisted: bool | None =  None




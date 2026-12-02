from fastapi import Depends, HTTPException, status
from enum import Enum

from pwdlib import PasswordHash

from backend.app.core.auth.o_auth import get_current_user
from backend.app.models.user import User
Hasher = PasswordHash.recommended()


# hash password
def hash_password(password: str) -> str:
    return Hasher.hash(password=password)


# verify password
def verify_password(plain_pass: str, hashed_pass:str) -> bool:
    return Hasher.verify(password=plain_pass, hash=hashed_pass)





class UserRole(str, Enum):
    TREKKER = "trekker"
    STAFF = "staff"
    ADMIN = "admin"

# for RBC validation
def require_roles(*allowed_roles: UserRole):
    async def role_checker(
        current_user: User = Depends(get_current_user),
    ) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required role: {', '.join(r.value for r in allowed_roles)}",
            )
        return current_user

    return role_checker


# Specific shortcuts built from the factory
require_admin = require_roles(UserRole.ADMIN)
require_staff = require_roles(UserRole.STAFF, UserRole.ADMIN)  # Admins can usually access guide routes too
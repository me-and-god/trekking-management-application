from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, DateTime
import uuid
from enum import Enum

from app.core.base import Base


class UserRole(str, Enum):
    ADMIN = "admin"
    STAFF = "staff"
    TREKKER = "trekker"
    

class User(Base):
    __tablename__="users"

    id              : Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    name            : Mapped[str]       = mapped_column(String(50), nullable=False)
    email           : Mapped[str]       = mapped_column(String, unique=True, nullable=False)
    password_hash   : Mapped[str]       = mapped_column(String, unique=True, nullable=False)
    role            : Mapped[UserRole]  = mapped_column(String, nullable=True)
    is_active       : Mapped[bool]      = mapped_column(Boolean, nullable=False, default=True)
    is_blacklisted  : Mapped[bool]      = mapped_column(Boolean, nullable=False, default=False)
    created_at      : Mapped[DateTime]  = mapped_column(DateTime, nullable=False)
    updated_at      : Mapped[DateTime]  = mapped_column(DateTime, nullable=False)






from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
import uuid

from app.core.base import Base




class User(Base):
    __tablename__="users"

    id : Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name : Mapped[str] = mapped_column(String(50), nullable=False)
    

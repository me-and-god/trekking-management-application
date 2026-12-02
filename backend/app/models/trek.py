import uuid
from datetime import date, datetime, timezone
from enum import Enum as PyEnum

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    Enum as SQLEnum,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID  # Or use sqlalchemy.Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import Uuid

from app.core.base import Base


class TrekLevel(str, PyEnum):
    EASY = "Easy"
    MODERATE = "Moderate"
    HARD = "Hard"


class Status(str, PyEnum):
    PENDING = "Pending"
    APPROVED = "Approved"
    OPEN = "Open"
    CLOSED = "Closed"
    COMPLETED = "Completed"


class TrekRoute(Base):
    __tablename__ = "trekroute"
    __table_args__ = (
        CheckConstraint("duration_days >= 0"),
    )

    id              : Mapped[uuid.UUID]     = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name            : Mapped[str]           = mapped_column(String(150), nullable=False)
    location        : Mapped[str]           = mapped_column(String(150), nullable=False)
    difficulty      : Mapped[TrekLevel]     = mapped_column(
                                            SQLEnum(TrekLevel, name="trek_level_enum"), nullable=False
                                        )
    description     : Mapped[str]           = mapped_column(Text, nullable=False)
    duration_days   : Mapped[int]           = mapped_column(Integer, nullable=False)
    created_at      : Mapped[datetime]      = mapped_column(
                                            DateTime(timezone=True), server_default=func.now(), nullable=False
                                        )
    updated_at      : Mapped[datetime]      = mapped_column(
                                            DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
                                        )

    # Relationships (optional, makes querying treks for a route much easier)
    treks           : Mapped[list["Trek"]] = relationship(back_populates="route", cascade="all, delete-orphan")


class Trek(Base):
    __tablename__ = "trek"
    __table_args__= (
                    CheckConstraint("capacity >= 0"),
                    CheckConstraint("end_date >=  start_date"),
                )

    id                  : Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    route_id            : Mapped[uuid.UUID] = mapped_column(
                                                ForeignKey("trekroute.id", ondelete="CASCADE"), nullable=False, index=True
                                            )
    start_date          : Mapped[date]      = mapped_column(Date, nullable=False)
    end_date            : Mapped[date]      = mapped_column(Date, nullable=False)
    capacity            : Mapped[int]       = mapped_column(Integer, nullable=False)
    status              : Mapped[Status]    = mapped_column(
                                                SQLEnum(Status, name="trek_status_enum"), default=Status.PENDING, nullable=False
                                            )
    created_at          : Mapped[datetime]  = mapped_column(
                                                DateTime(timezone=True), server_default=func.now(), nullable=False
                                            )
    updated_at          : Mapped[datetime]  = mapped_column(
                                                DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
                                            )

    route               : Mapped["TrekRoute"] = relationship(back_populates="treks")
    staff_assignments   : Mapped[list["TrekStaffAssignment"]] = relationship(
                                                back_populates="trek", cascade="all, delete-orphan"
                                            )


class TrekStaffAssignment(Base):
    __tablename__ = "trekstaffassign"
    __table_args__ = (
                        UniqueConstraint("trek_id", "staff_id", name="uq_trek_staff_assignment"),
                    )

    id          : Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    trek_id     : Mapped[uuid.UUID] = mapped_column(
                                            ForeignKey("trek.id", ondelete="CASCADE"), nullable=False, index=True
                                        )
    staff_id    : Mapped[uuid.UUID] = mapped_column(
                                            ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
                                        )
    assigned_at : Mapped[datetime] = mapped_column(
                                            DateTime(timezone=True), server_default=func.now(), nullable=False
                                        )

    trek        : Mapped["Trek"] = relationship(back_populates="staff_assignments")
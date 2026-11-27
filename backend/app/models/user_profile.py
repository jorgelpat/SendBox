from datetime import datetime

from sqlalchemy import (
    text,
    BigInteger, 
    DateTime, 
    String, 
    Identity, 
    Boolean, 
    CheckConstraint, 
    Index
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User

class UserProfile(Base):
    __tablename__ = "user_profiles"

    __table_args__ = (
        CheckConstraint(
            "TRIM(correo) <> ''",
            name="chk_user_profiles_correo"
        ),
        Index(
            "uq_user_profiles_correo",
            text("LOWER(TRIM(correo))"),
            unique=True
        ),
    )

    # Identity(always=True) indica que postgre genera el identificador automáticamente
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    nombre: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    numero_documento: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    telefono: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )

    correo: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    email_verified: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("false")
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("now()")
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("now()")
    )

    user: Mapped["User | None"] = relationship(
        "User",
        back_populates="profile",
        uselist=False
    )

